
def min_max(arr):
    minimum = min(arr)
    maximum = max(arr)

    if maximum == minimum:
        return [0.0] * len(arr)

    result = []

    for x in arr:
        normalized = (x - minimum) / (maximum - minimum)
        result.append(float(normalized))

    return result
