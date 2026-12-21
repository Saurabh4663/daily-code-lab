"""Evaluate a binary classifier at a chosen threshold without dependencies."""


def precision_recall(examples, threshold=0.5):
    """Return (precision, recall), using None for undefined ratios."""
    if not 0 <= threshold <= 1:
        raise ValueError("threshold must be between 0 and 1")
    hits = predicted = positives = 0
    for label, score in examples:
        if label not in (0, 1) or not 0 <= score <= 1:
            raise ValueError("expected a binary label and a probability")
        flagged = score >= threshold
        predicted += flagged
        positives += label
        hits += flagged and label
    return (hits / predicted if predicted else None,
            hits / positives if positives else None)
