def rotate_list(lst, k, direction='right'):
    n = len(lst)
    k = k % n
    if direction == 'right':
        return lst[-k:] + lst[:-k]
    elif direction == 'left':
        return lst[k:] + lst[:k]
    else:
        raise ValueError("Direction must be 'right' or 'left'")
