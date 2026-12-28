def split_amount(total, weights):
    """Divide `total` cents in proportion to `weights` (largest remainder method).

    All arithmetic is done on integers, so the result is exact for any size of
    `total` and always adds up to `total`.
    """
    # An empty list also has the sum 0, so this one check covers both error cases.
    weight_sum = sum(weights)
    if weight_sum == 0:
        raise ValueError("at least one weight must be positive")

    # Step 1: everyone gets the exact part rounded down. The remainders all have
    # the same denominator (weight_sum), so they can be compared as integers.
    shares = [total * weight // weight_sum for weight in weights]
    remainders = [total * weight % weight_sum for weight in weights]

    # Rounding down loses less than one cent per person, so there are always
    # fewer cents left over than there are people.
    left_over = total - sum(shares)

    # Step 2: order people by remainder, largest first. The position in the list
    # is the second part of the key, so equal remainders are decided by position.
    order = sorted(
        range(len(weights)),
        key=lambda i: (remainders[i], i),
        reverse=True,
    )

    # Step 3: hand out the cents that are left, one per person.
    for i in order[:left_over]:
        shares[i] += 1

    return shares
