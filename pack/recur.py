def ladder_iter(n):
    if n==1 or n==0:
        return 1
    a=1
    b=2
    for i in range(n-2):
        b=a+b
        a=b-a
    return b
def ladder_recur(n):
    try:
        if n==1:
            return 1
        elif n==2:
            return 2
        else:
            return ladder_recur(n-1)+ladder_recur(n-2)
    except:
        raise TypeError()