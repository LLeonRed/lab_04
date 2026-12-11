def insertion(n: list):
    for i in range(len(n)):
        cur=n[i]
        n.pop(i)
        for j in range(i-1, -1, -1):
            if cur>=n[j]:
                n.insert(j+1, cur)
                break
        else:
            n.insert(0,cur)
    return n

def merged(n: list):
    m = n.copy()
    cur=1
    i=0
    a=0
    b=0
    at=0
    bt=0
    while cur!=len(m):
        if b+cur+i>=len(m) or a+i>=len(m):
            a=0
            b=0
            at=0
            bt=0
            i=0
            cur*=2
            if cur>=len(m):
                break
        elif at==cur or bt==cur:
            a=0
            b=0
            at=0
            bt=0
            i+=(cur*2)
        elif m[a+i]>=m[cur+i+b]:
            rp=m[cur+i+b]
            m.pop(cur+i+b)
            m.insert(a+i, rp)
            a+=1
            b+=1
            bt+=1
        elif m[a+i]<m[cur+i+b]:
            a+=1
            at+=1
    return m


