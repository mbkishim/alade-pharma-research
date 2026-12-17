# Alade Pharma Research

Advancing science. Improving lives.

## Overview

Alade Pharma Research is an independent, open-source pharmaceutical research software initiative focused on oncology, clinical research and reproducible scientific analysis.

## Dedication

This project is named in honour of my father, whose guidance, inspiration and influence continue to motivate my personal, professional and scientific journey.

## Current capabilities

- Public clinical trial data retrieval from ClinicalTrials.gov.
- Cancer-specific clinical trial searches.
- Extraction of trial identifiers, titles, recruitment status and study phases.
- Structured CSV exports.
- Automated Python testing using GitHub Actions.

## Research validation

On 17 December 2026, the initial prototype successfully retrieved and exported 20 breast cancer clinical trial records.

Automated unit tests and live API integration tests passed.

This demonstrates basic software functionality, not clinical validation.

## Usage

Requires Python 3. No external dependencies.

```bash
python trials.py "breast cancer" --limit 20 --output trials.csv
```

## Testing

```bash
python -m unittest -v
```

## Scientific data source

https://clinicaltrials.gov/data-api/api

## Development roadmap

- Advanced clinical trial comparison
- PubMed scientific literature integration
- Oncology drug information
- Pharmaceutical safety data exploration
- Interactive research dashboards
- Reproducible scientific research workflows

These features are planned and not yet implemented.

## Limitations

This is an experimental research and educational tool, not a clinically validated medical device.

Registry information may be incomplete or outdated. The current tool retrieves one page of up to 100 records and does not constitute a comprehensive systematic review.

No identifiable patient information should be submitted.

## Contributions

Scientific feedback, bug reports, documented improvements and open-source collaboration are welcome.

## License

MIT License.

## Founder and maintainer

Alade Mubarak Ayotunde
Berlin, Germany

Established December 2026.
