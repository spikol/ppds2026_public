import numpy as np

data = np.genfromtxt("out.csv", delimiter=",", dtype=str, encoding="utf-8")
print(data.shape)

cities = data[0, 1:]
nice = data[x, 1:].astype(int)
naughty = data[x, 1:].astype(int)

print("The TOTALS are (nice and naughty)", nice.sum(), naughty.sum())

share = nice / (nice + naughty) * 100
best = np.argmax(share)
print("Nicest:", cities[best], round(share[best], 1))
worst = np.argmin(share)
print("Naughtiest:", cities[worst], round(share[worst], 1))