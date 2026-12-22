def palindrome(ls):
    left = 0
    right = len(ls)-1
    isp = None
    while left<right:
        isp = False
        if ls[left] == ls[right]:
            isp = True
            left +=1
            right -=1
        else:
            isp = False
            left +=1
            right -=1
    if isp == True:
        return "palindrome"
    else:
        return "not palindrome"

ls = [8,6,5,5,6,8]
print(palindrome(ls))