def move_zero(arr):
    left = 0
    right = 0

    while right < len(arr):
        if arr[right] != 0:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1

        right += 1

    return arr


arr = [1, 0, 2, 0, 4]
print(move_zero(arr))

# Output: [1, 2, 4, 0, 0]