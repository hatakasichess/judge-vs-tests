def split_amount(total, weights):
    weight_sum = sum(weights)
    if weight_sum == 0:
        raise ValueError("at least one weight must be positive")

    exact = [total * weight / weight_sum for weight in weights]
    shares = [total * weight // weight_sum for weight in weights]
    left_over = total - sum(shares)

    by_remainder = sorted(range(len(weights)), key=lambda i: shares[i] - exact[i])
    for i in by_remainder[:left_over]:
        shares[i] += 1
    return shares
