# Five-Minute Defense Plan

The presentation consists of exactly five slides, including the title slide. Each speaker has approximately two and a half minutes. The presentation is followed by a three-minute Q&A session.

## Slide 1 — Title and Introduction

Zhadyra · 0:00–0:15

Introduce the authors, university and final research title:

*Confidence and Accuracy in Human Classification of AI-Generated Phishing and Legitimate Emails.*

## Slide 2 — Research Problem, Gap and Contributions

Zhadyra · 0:15–1:00

Explain why confident email judgments can still be incorrect. Distinguish phishing classification from authorship recognition and click-based outcomes.

Introduce the three research questions concerning classification performance, confidence under equal class weights and the distribution of confident errors.

Explain the original contributions of the secondary analysis.

## Slide 3 — Data and Methodology

Zhadyra · 1:00–2:30

Explain the transition from the pilot survey to secondary data analysis following peer review and with the instructor's approval.

Credit Scott Altiparmak and the public Zenodo dataset. Explain the preprint status, Phase 2 selection and the distinction between 683 participants and 7,973 repeated judgments.

Describe the reconstruction of the confusion matrix, verification of aggregate counts, balanced accuracy and reference rules.

Clarify that both phishing and legitimate messages were AI-generated.

Transition to Meirim: “What changes when we give the two classes equal weight?”

## Slide 4 — Results and Baselines

Meirim · 2:30–4:00

Present the main statistical results:

- Human accuracy: 80.31%.
- Majority-class baseline: 69.58%.
- Fair-coin baseline: 50%.
- Balanced accuracy: 81.88%.
- Recall: 77.87%.
- False positive rate: 14.10%.
- Sensitivity (d′): 1.8434.
- Response criterion (c): 0.1540.

Show that balanced accuracy increases across confidence levels: 63.70%, 74.95% and 85.64%.

Explain the distinction between 889 out of 5,758 certain judgments being incorrect (15.44%) and 889 out of 1,570 errors being marked certain (56.62%).

## Slide 5 — Conclusion, Limitations and Future Work

Meirim · 4:00–5:00

Summarize the answers to the three research questions.

Explain that 72.22% of judgments were marked certain, which accounts for the large proportion of errors in this confidence category.

Discuss the main limitations: repeated judgments, aggregate data, the game-based setting and the absence of a human-authored comparison group.

Recommend independent replication using participant-level data, informed consent and numerical confidence estimates.

Conclude by recommending that evaluators report both error rates and error counts.

## Peer Review Integration

The revised manuscript addresses all four peer reviews. The Response Letter documents 35 numbered comments:

- 20 addressed.
- 8 partially addressed.
- 7 no longer applicable following the methodological change.

One additional reviewer recommendation is addressed separately.

The revisions include explicit research questions, a comparative literature table, ethical considerations, data availability, additional statistical metrics and clearer limitations.

## Questions for Both Speakers

Why use a preprint?

The public aggregate counts permit transparent and reproducible analysis. Conclusions remain limited to the published dataset and require independent replication.

Why are there no p-values or participant-level confidence intervals?

Participants and items repeat. The aggregate tables cannot recover their dependence structure.

What is original in this research?

Reconstructing and checking classification counts, comparing reference rules, standardizing class weights across confidence levels and calculating pooled signal detection metrics.

Can we infer that AI-generated phishing is more deceptive than human-written phishing?

No. There is no matched human-authored comparison group.

What does positive response criterion mean?

It indicates a slightly conservative tendency to classify messages as phishing under the signal detection model.

How were the results verified?

The analysis uses automated data integrity checks and nine unit tests. The results can be reproduced using the public repository.

## Reproducibility

Run:


python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python main.py


All nine automated tests should pass, and the generated statistical results should match the final manuscript.