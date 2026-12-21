def Display(ls):
    stack = []
    for i in ls:
        stack.append(i)
    for i in range(len(stack)):
        x = stack.pop()
        print(x)
ls = [1,2,3,4,5]
Display(ls)