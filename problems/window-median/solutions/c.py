def medians(values, size):
    o = []
    i = 0
    while i + size <= len(values):
        w = []
        j = i
        while j < i + size:
            k = 0
            while k < len(w):
                if w[k] > values[j]:
                    break
                k = k + 1
            w = w[0:k] + [values[j]] + w[k:]
            j = j + 1
        if size % 2 == 1:
            m = w[(size - 1) // 2]
        else:
            m = w[size // 2] + w[size // 2 - 1]
            if m % 2 == 1:
                m = m - 1
            m = m // 2
        o = o + [m]
        i = i + 1
    return o
