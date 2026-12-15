# Study design

This descriptive secondary analysis uses a fixed public release. The target is the proportion of correct judgments in Phase 2 of the Threat Terminal study. Each answer has equal weight. Individuals with more answers contribute more weight.

## Questions

**RQ1.** How accurately did participants classify messages relative to chance and majority prediction, and what were the two error rates?

**RQ2.** Does accuracy increase with reported confidence under both observed and equal class weights?

**RQ3.** What fraction of certain judgments were wrong, and what fraction of errors were certain?

## Analysis flow

```mermaid
flowchart LR
  A[Three archived CSVs] --> B[Check hashes and counts]
  B --> C[Six class and confidence cells]
  C --> D[Confusion matrix]
  C --> E[Confidence groups]
  D --> F[Benchmark table]
  E --> G[Equal class weighting]
```

The positive class is phishing. Correct phishing and legitimate judgments are TP and TN. Subtract each from its actual class total for FN and FP respectively. Accuracy = (TP + TN) / N. Recall = TP / (TP + FN). Specificity = TN / (TN + FP). False negative and false positive rates are the complements of recall and specificity respectively.

For each confidence level, compute both pooled accuracy and the simple mean of recall and specificity. The latter fixes both class weights at one half. The fair coin has expected accuracy 50%. A constant majority prediction uses the observed class shares as a descriptive reference. Neither baseline needs training.

## Boundaries

Phase 2 follows a change to the interface. Pooling phases could confound that change with performance. Repeated participants and messages make independent-trial tests inappropriate. The public tables do not support individual calibration, participant-level bootstrap or causal effects. Confidence is ordinal. No probabilities are assigned to its labels. The literature comparison is purposive and does not pool outcome measures.

## Decision measures and interpretation

For RQ1 let H = TP/(TP+FN) and F = FP/(FP+TN). Under the equal-variance Gaussian convention d′ = z(H) − z(F) and c = −(z(H) + z(F))/2, with z the standard normal quantile (Stanislaw and Todorov, 1999). Apply these to pooled rates only. For H or F equal to zero or one the code leaves both fields blank. There is no continuity correction. These indices are dimensionless. A positive c places the criterion above the neutral midpoint.

For RQ2 compute pooled and balanced accuracy separately within guessing, likely and certain. For RQ3 the same 889 errors are divided by 5,758 certain answers and by 1,570 errors respectively. The latter proportion reflects how often people responded with certainty. No independent-trial significance tests were performed. Cluster resampling, per-item deletion and crossed models require linked response records.

## Ethics and design

We analyzed public aggregate counts, recruited nobody and received no individual records. We make no assertion about approval, exemption or consent for the original study. [The author](https://scottaltiparmak.com/research) describes voluntary Research Mode participation, randomized draws from the remaining pool and feedback. [The release](https://doi.org/10.5281/zenodo.24663384) documents exclusions and the interface change. Both simulated classes were AI-generated. Data integrity checks cannot independently validate message labels.
