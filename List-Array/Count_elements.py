def count_elements(ls):
    cnt = 0
    stack = []
    for i in ls:
        stack.append(i)
    for ch in stack:
        cnt +=1
    return cnt
ls = [1,2,3,4,5]
print(count_elements(ls))