# OncoPharm Research Toolkit

An early-stage research software project for exploring public oncology clinical trial metadata. Intended for research and education, not clinical decision-making.

## Current prototype
Search ClinicalTrials.gov by condition and export trial identifiers, titles, recruitment status, phases and source links to CSV. Python 3, no external dependencies.

```sh
python trials.py "breast cancer" --limit 20 --output trials.csv
```

Source: https://clinicaltrials.gov/data-api/api

Live API integration has not yet been tested. Registry data may be incomplete or outdated. Results are not evidence of treatment efficacy. No patient-level data is collected.

## Roadmap
Trial comparison, PubMed literature retrieval, drug information and aggregate safety data exploration. These are planned, not implemented.

## Contributions
Bug reports, reproducible tests and documented improvements are welcome. Do not submit identifiable patient information. A public release should include a maintainer-approved open-source license.

## Local verification
Run `python -m unittest -v` to test extraction and empty responses using synthetic mocked data. These tests do not verify live API availability or scientific validity. The current tool retrieves one page (up to 100 records), not a comprehensive systematic review. Select an MIT license on GitHub if you agree to its terms.
