def two_sum(tar, arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        x = arr[left] + arr[right]

        if x == tar:
            return left, right

        elif x < tar:
            left += 1

        else:
            right -= 1

    return None


arr = [1, 2, 3, 4, 5]
target = 8

print(two_sum(target, arr))