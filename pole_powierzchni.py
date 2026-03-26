import numpy as np

dane = np.loadtxt("139409.dat")

x = dane[:, 0]
y = dane[:, 1]
z = dane[:, 2]

X = x[0:20]
Y = y[0:20]
Z = z[0:20]

pole = 0
for i in range(20):
    pole += ((Z[i] + Z[i]) * 0.1) / 2
print("Pole powierzchni:", pole)
