"""Retrieve public oncology trial metadata from ClinicalTrials.gov."""
import argparse, csv, json
from urllib.request import urlopen
from urllib.parse import urlencode

def search(condition, limit=20):
    url = 'https://clinicaltrials.gov/api/v2/studies?' + urlencode({'query.cond': condition, 'pageSize': limit})
    with urlopen(url, timeout=30) as response:
        data = json.load(response)
    for study in data.get('studies', []):
        p = study['protocolSection']; i = p['identificationModule']
        yield {'nct_id': i['nctId'], 'title': i['briefTitle'], 'status': p.get('statusModule', {}).get('overallStatus', ''), 'phases': '; '.join(p.get('designModule', {}).get('phases', [])), 'url': 'https://clinicaltrials.gov/study/' + i['nctId']}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('condition'); parser.add_argument('--limit', type=int, choices=range(1,101), default=20, metavar='1-100'); parser.add_argument('--output', default='trials.csv')
    args = parser.parse_args()
    rows = list(search(args.condition, args.limit))
    with open(args.output, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=['nct_id','title','status','phases','url']); writer.writeheader(); writer.writerows(rows)
    print(f'Exported {len(rows)} studies to {args.output}')
