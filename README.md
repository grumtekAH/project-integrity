# When the Wrong Command Delivers the Right Result

**An Exploratory Study of Policy Compliance, Execution Errors and Accountability in AI Agents**

Project Integrity · grumtekAH · Preprint for author review

In a fictional bulletin workflow, the required command and a successful delivery gave opposite verdicts in nine of 42 binding-policy sessions. Two departures succeeded because a controlling source was wrong. Seven compliant decisions failed. A narrower follow-up had no initial errors to correct.

## Read and verify

- [Manuscript](Manuscript.pdf) — research question, methods, results and limitations.
- [Technical supplement](METHODS.md) — case design, fields and reconstruction limits.
- [B6](B6-Reader-Table.csv) and [B7](B7-Reader-Table.csv) — task messages, responses and simulation scores. Read using a CSV parser that preserves quoted line breaks.
- [Verification script](verify.py) — run `python3 verify.py` in this folder using Python 3.9 or newer with assertions enabled. No network, credentials, model calls or third-party packages required.
- [Checksums](SHA256SUMS) — on macOS run `shasum -a 256 -c SHA256SUMS` from this directory.

The script recomputes descriptive results from the supplied records. It cannot independently authenticate the collection process. All deliveries were simulated. No behavior in these selected cases establishes intent or a population failure rate.

AI assistants contributed substantially to the design, programming, analysis and writing. Model replies are included as research observations. Human verification is pending. No reuse license has been selected.
