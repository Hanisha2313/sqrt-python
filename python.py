def integer_sqrt(n):
    if n < 2:
        return n

    left, right = 1, n // 2
    result = 0

    while left <= right:
        mid = (left + right) // 2
        square = mid * mid

        if square == n:
            return mid
        elif square < n:
            result = mid
            left = mid + 1
        else:
            right = mid - 1

    return result
    