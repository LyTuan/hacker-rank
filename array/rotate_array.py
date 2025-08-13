def rotate_array(arr, direction, k):
    if len(arr) == 0:
        return arr
    k = k % len(arr)
    if direction == 'L':
        arr[:] = arr[-k:] + arr[:-k]
    if direction == 'R':
        arr[:] = arr[k:] + arr[:k]
    return arr
