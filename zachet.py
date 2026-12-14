
def f(x):
    return x**3 - x - 2

def df(x):
    return 3 * x**2 - 1

a = 1.0
b = 2.0
eps = 1e-3

mono = all(df(1 + i * 0.01) > 0 for i in range(101))
print("1. f(a)*f(b) =", f(a) * f(b), "mono:", mono)

ca = a
cb = b
for k in range(1, 4):
    m = (ca + cb) / 2
    print("2. Итер", k, ": отрезок =", [ca, cb], "m =", m, "f(m) =", round(f(m), 6))
    if f(ca) * f(m) < 0:
        cb = m
    else:
        ca = m
def bisect_by_arg():
    la = a
    lb = b
    it = 0
    while True:
        it += 1
        lm = (la + lb) / 2
        if abs(lb - la) < eps:
            return it, lm
        if f(la) * f(lm) < 0:
            lb = lm
        else:
            la = lm

def bisect_by_func():
    la = a
    lb = b
    it = 0
    while True:
        it += 1
        lm = (la + lb) / 2
        if abs(f(lm)) < eps:
            return it, lm
        if f(la) * f(lm) < 0:
            lb = lm
        else:
            la = lm

res_arg = bisect_by_arg()
it_arg = res_arg[0]
x_arg = res_arg[1]

res_func = bisect_by_func()
it_func = res_func[0]
x_func = res_func[1]
print("3. |b-a|<eps:", it_arg, "итер., x =", round(x_arg, 6))
print("   |f(m)|<eps:", it_func, "итер., x =", round(x_func, 6))
m_round = round(m, 2)
abs_err = abs(m - m_round)
rel_err = abs_err / abs(m_round)
print("4. Округление:", m, "->", m_round, "Δ =", round(abs_err, 4), "δ =", round(rel_err, 6))
