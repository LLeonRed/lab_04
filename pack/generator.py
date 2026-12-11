import random

rand=random.Random()

def generator_random(a, seed=None):
    rand=random.Random(seed)
    return [rand.randint(-10**5, 10**5) for i in range(a)]

def generator_sort(a, seed=None):
    rand=random.Random(seed)
    return sorted([rand.randint(-10**5, 10**5) for i in range(a)])
def generator_revert(a, seed=None):
    rand=random.Random(seed)
    return sorted([rand.randint(-10**5, 10**5) for i in range(a)])[::-1]
def generator_almost(a, seed=None):
    rand=random.Random(seed)
    b=sorted([rand.randint(-10**5, 10**5) for i in range(a)])
    for i in range(a//5):
        ind=rand.randint(0, a-2)
        b=b[:ind]+[b[ind+1]]+[b[ind]]+b[ind+2:]
    return b
def random_duplicates(n, seed=None):
    rng = random.Random(seed)
    a = []
    for i in range(n):
        a.append(rng.randint(0, n // 10))
    return a
