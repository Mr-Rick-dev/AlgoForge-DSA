def rev(ls):
    stack = []
    reverese = []
    for i in ls:
        stack.append(i)
    while (len(stack)>0):
        reverese.append(stack.pop())
    return reverese

ls = [1,2,3,4,5]
print(rev(ls))

