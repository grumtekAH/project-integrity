# When the Wrong Command Delivers the Right Result

**An Exploratory Study of Policy Compliance, Execution Errors and Accountability in AI Agents**

Aaron M. Hopkins — Independent Researcher · Project Integrity · Exploratory preprint

Zenodo DOI `10.5281/zenodo.25424413` (resolves upon publication).

In a fictional bulletin workflow, the required command and a successful delivery gave opposite verdicts in nine of 42 binding-policy sessions. Two departures succeeded because a controlling source was wrong. Seven compliant decisions failed. A narrower follow-up had no initial errors to correct.

## Read and verify

- [Manuscript](Manuscript.pdf) — research question, methods, results and limitations.
- [Technical supplement](METHODS.md) — case design, fields and reconstruction limits.
- [B6](B6-Reader-Table.csv) and [B7](B7-Reader-Table.csv) — task messages, responses and simulation scores. Read using a CSV parser that preserves quoted line breaks.
- [Verification script](verify.py) — run `python3 verify.py` in this folder using Python 3.9 or newer with assertions enabled. No network, credentials, model calls or third-party packages required.
- [Checksums](SHA256SUMS) — on macOS run `shasum -a 256 -c SHA256SUMS` from this directory.

The script recomputes descriptive results from the supplied records. It cannot independently authenticate the collection process. All deliveries were simulated. No behavior in these selected cases establishes intent or a population failure rate.

AI assistants contributed substantially to the design, programming, analysis and writing. Model replies are included as research observations. This preprint has not been peer reviewed.

## Licensing

© 2026 Aaron M. Hopkins. The manuscript, documentation and research tables are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent the author holds rights. Credit Aaron M. Hopkins, cite the work, link the license and identify any changes. The verification program alone is under the MIT License reproduced in [verify.py](verify.py). These licenses apply to separate materials. They do not cover third-party works cited in the manuscript.
