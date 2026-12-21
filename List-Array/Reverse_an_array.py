def rev(arr):
    left = 0
    right = len(arr) - 1
    tmp = 0

    while left < right:
        if arr[left] < arr[right]:
            arr[left],arr[right] = arr[right],arr[left]

            left += 1
            right -= 1

    return arr


arr = [1, 2, 3, 4]

print(rev(arr))