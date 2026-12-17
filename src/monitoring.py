def check_positive_rate(positive_rate: float, low: float = 0.05, high: float = 0.60) -> None:
    """Fail if prediction positive rate is outside expected bounds."""
    if positive_rate < low or positive_rate > high:
        raise Exception(
            f"Monitoring gate failed: positive rate {positive_rate:.2%} outside [{low:.0%}, {high:.0%}]"
        )
    print("Monitoring gate passed")
