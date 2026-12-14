# Five-minute defense plan

Aim for two and a half minutes each. Use four slides, then allow three minutes for questions.

## Zhadyra · 0:00–1:00 · Why confidence matters

Ask how a group with high accuracy can still contain most mistakes. Define the target as correctly classifying an email as phishing or legitimate. Separate this from guessing authorship or measuring clicks. Explain why the project uses a published aggregate dataset. Introduce the question of whether the confidence gradient persists after class balancing.

## Zhadyra · 1:00–2:30 · Where the numbers come from

Show the analysis flow from the paper. Credit Scott Altiparmak and Zenodo. Describe the preprint status, Phase 2 selection and 683 people contributing 7,973 judgments. Explain the six cells and why participant counts cannot be added. Show the independent false alarm check within the release. Pass to Meirim with “What changes when we give the two classes equal weight?”

## Meirim · 2:30–4:00 · What the results show

Show the confidence figure and the majority reference. Use one example to explain balanced accuracy. Human judgments achieved 80.31% pooled accuracy versus 69.58% for the majority rule. Balanced accuracy was 81.88% versus 50%. Explain that the confidence ordering persists within each class. Show 889 / 5,758 and 889 / 1,570. Pause to let the audience read the denominators.

## Meirim · 4:00–5:00 · What can be concluded

Explain that 72.22% of answers were certain. A low error rate applied to many answers can still yield many errors. Highlight repeated judgments, a game setting and limited access to individual records. Suggest an independent replication with consent and probability estimates. End by recommending that evaluators report both error rates and counts.

## Questions for both speakers

- Why use a preprint? The accessible counts permit transparent checks. Conclusions are limited to this release and should be replicated.
- Why no p-value? Participants and items repeat. Aggregate cells cannot recover their dependence.
- What is original? Reconstructing and checking counts, comparing baselines, and standardizing class weights across confidence levels. The original study collected all judgments.
- Can we infer AI is more deceptive? There is no human-written comparison group.
