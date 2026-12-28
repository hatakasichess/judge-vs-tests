def split_amount(total, weights):
    weight_sum = sum(weights)
    if weight_sum == 0:
        raise ValueError("at least one weight must be positive")

    shares = [round(total * weight / weight_sum) for weight in weights]
    shares[-1] += total - sum(shares)
    return shares
