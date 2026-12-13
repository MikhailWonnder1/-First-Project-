def counter_add(k):
    def counter(p):
        nonlocal k
        k+=5
        return k*p
    return counter

k = 5
c1 = counter_add(3)
print(c1(k))