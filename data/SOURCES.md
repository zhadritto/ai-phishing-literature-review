# Source and reuse

Scott Altiparmak (2026). *Human Detection of AI-Generated Phishing: Final Results from the Threat Terminal Study*. Zenodo, 29 November 2026. [Preprint and data](https://doi.org/10.5281/zenodo.24663384). The study has not been peer reviewed at the time of this analysis.

[Original aggregate release](https://zenodo.org/records/24663384/files/Altiparmak_2026_Threat_Terminal_Aggregate_Results_and_Code.zip?download=1) · archive MD5 published by Zenodo `f2727eee57372cc19303db4f5308a9a6`.

The three files in raw/ are unmodified copies from aggregate_tables/. SHA256SUMS records the exact bytes. The underlying data and our adapted tables and figures are shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include Phase 2 selection, aggregation across classes, derived rates, baselines and new figures. The MIT license covers project code. No endorsement is implied.

| Table | Interpretation |
|---|---|
| sample_after_exclusions | Select set = Phase 2. participants counts people, answers counts judgments. |
| accuracy_P2_by_class_confidence | Six cells. answers is the denominator and events counts correct judgments. Participants may recur across rows. |
| false_alarms_by_phase | Select phase = Phase 2. Here events counts false alarms. Use only to check the reconstructed total. |

The rounded rate and Wilson limits belong to the original release. We use integer counts. No individual responses or email content are included. To update the source, document a new version and review expected results before changing checksums.
