"""Answer-weighted descriptive estimates. Rates are percentages. Signal-detection indices are unitless."""
from statistics import NormalDist

from .load_data import CLASSES, LEVELS


def signal_detection(hits, positives, alarms, negatives):
    """Equal-variance Gaussian indices for pooled decisions only.

    Boundary rates have no finite inverse normal. Leave them undefined
    rather than introducing a correction without a specified model.
    """
    if not (0 < hits < positives and 0 < alarms < negatives):
        return {"d_prime": None, "criterion": None}
    z = NormalDist().inv_cdf
    h, f = z(hits / positives), z(alarms / negatives)
    return {"d_prime": h - f, "criterion": -(h + f) / 2}


def analyze(cells):
    def counts(c, levels):
        return tuple(sum(cells[c, l][i] for l in levels) for i in (0, 1))

    (p, tp), (neg, tn) = [counts(c, LEVELS) for c in CLASSES]
    fp, fn = neg - tn, p - tp
    n, errors = p + neg, fp + fn
    sensitivity, specificity = tp / p, tn / neg
    scores = dict(accuracy=(tp + tn) / n, recall=sensitivity, specificity=specificity,
                  false_positive_rate=fp / neg, false_negative_rate=fn / p,
                  balanced_accuracy=(sensitivity + specificity) / 2)
    groups = []
    for l in LEVELS:
        (a, x), (b, y) = [cells[c, l] for c in CLASSES]
        total, correct = a + b, x + y
        groups.append(dict(level=l, answers=total, correct=correct, errors=total-correct,
                           accuracy=100*correct/total, answer_share=100*total/n,
                           error_share=100*(total-correct)/errors if errors else None,
                           recall=100*x/a, specificity=100*y/b,
                           balanced_accuracy=50*(x/a+y/b)))
    return {
        "signal_detection": [signal_detection(tp, p, fp, neg)],
        "confusion": [dict(actual="phishing", phishing=tp, legitimate=fn),
                      dict(actual="legitimate", phishing=fp, legitimate=tn)],
        "metrics": [dict(metric=k, percent=100*v) for k, v in scores.items()],
        "confidence": groups,
        "baselines": [
            dict(method="Fair coin (expected)", accuracy=50., balanced_accuracy=50.),
            dict(method="Majority class", accuracy=100*max(p, neg)/n, balanced_accuracy=50.),
            dict(method="Human judgments", accuracy=100*scores["accuracy"],
                 balanced_accuracy=100*scores["balanced_accuracy"])]
    }
