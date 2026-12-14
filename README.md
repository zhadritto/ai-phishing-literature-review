# Confidence and accuracy in human detection of AI-generated phishing emails

**Zhadyra Kurmanova and Meirim Yersultan · Narxoz University**

[Four-page IEEE paper](reports/final_paper.pdf) · [Study design](docs/methodology.md) · [Source and license](data/SOURCES.md) · [Literature map](docs/literature.md) · [Notebook](notebooks/analysis.ipynb)

We reanalyze **7,973 judgments from 683 people** in Phase 2 of Scott Altiparmak's [Threat Terminal preprint and aggregate release](https://doi.org/10.5281/zenodo.24663384). The unit is an answer. The analysis uses one external dataset and no new survey records.

## Reproduce locally

Use Python 3.12. From the project root in a fresh virtual environment, run

```sh
python -m pip install -r requirements.txt
python main.py
python -m unittest discover -s tests -v
```

On Windows, use `py -3.12` if the Python launcher is needed. No account, private data, tokens, model weights or downloads are required after installation. The notebook is optional and uses the same Python environment in Jupyter. GitHub Actions runs the tests and rebuilds the analysis, then checks the tracked CSV values.

## Findings

| Measure | Result |
|---|---:|
| Correct judgments | 6,403 / 7,973 |
| Accuracy | 80.31% |
| Balanced accuracy | 81.88% |
| Phishing recall | 77.87% |
| Specificity | 85.90% |
| Miss rate | 22.13% |
| False alarm rate | 14.10% |

![Accuracy with observed and equal class weights by confidence](reports/figures/confidence.png)

Of 5,758 certain judgments, 889 were wrong (15.44%). Among all 1,570 errors, those same 889 made up 56.62%. Certain judgments represented 72.22% of all answers. The ordering by confidence persists under equal class weights. These associations do not establish causation or individual calibration.

## Files and checks

- `data/raw/` holds three unchanged CSV files. The loader checks their SHA-256 digests and reconciles Phase 2 totals. Preserve original line endings.
- `data/processed/` contains confusion counts, overall metrics, confidence groups and baselines. Rates use a 0–100 scale. Compute differences before rounding.
- `reports/figures/` contains PNG and vector PDF charts. Run the script to replace derived files. The manuscript is a separate typeset document.
- `reports/run_log.txt` records a verification run. For a new execution on Linux or macOS use `python main.py > run.txt`.
- For the paper, open the contents of `reports/` in Overleaf and choose `final_paper.tex` as the main document. Locally use TeX Live with IEEEtran, running pdfLaTeX, BibTeX and pdfLaTeX twice on the final_paper stem from that directory.

## Scope and credits

The public counts lack participant and item identifiers. The study cannot compare AI with human authorship, reproduce private mixed models or infer causal effects. The release is a preprint. See [data attribution](data/SOURCES.md) for CC BY 4.0 reuse. Project code uses the MIT license. OpenAI Codex assisted with code, analysis checks and manuscript preparation.
