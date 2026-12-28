def medians(values, size):
    result = []
    for i in range(len(values) - size + 1):
        window = values[i:i + size]
        window.sort()
        result.append(window[size // 2])
    return result
