# Study design

This descriptive secondary analysis uses a fixed public release. The target is the proportion of correct judgments in Phase 2 of the Threat Terminal study. Each answer has equal weight. Individuals with more answers contribute more weight.

## Questions

1. What are pooled accuracy, recall, specificity and balanced accuracy relative to two simple baselines?
2. Does the ordering of accuracy by confidence persist when each email class has equal weight?
3. How do the fraction of errors among certain answers and the fraction of all errors labeled certain differ?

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
