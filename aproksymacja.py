import numpy as np
import matplotlib.pyplot as plt

dane = np.loadtxt("139409.dat")

N = int(np.sqrt(len(dane[:, 0])))
M = int(len(dane[:, 0]) / N)

wiersze_z = [dane[i * M:(i + 1) * M, 2] for i in range(N)]
wiersze_x = [dane[i * M:(i + 1) * M, 1] for i in range(N)]

odchylenia = [np.std(wiersz) for wiersz in wiersze_z]

index_max_odchylenie = np.argmax(odchylenia)

X_wiersz = wiersze_x[index_max_odchylenie]
Z_wiersz = wiersze_z[index_max_odchylenie]


def aproksymacja_f1(X, Y):
    n = X.shape[0]
    M = np.zeros((3, 3))
    Y_mat = np.zeros((3, 1))
    for i in range(n):
        x = X[i]
        M[0][0] += x ** 4
        M[0][1] += x ** 3
        M[0][2] += x ** 2
        M[1][0] += x ** 3
        M[1][1] += x ** 2
        M[1][2] += x
        M[2][0] += x ** 2
        M[2][1] += x
        M[2][2] += 1
        Y_mat[0][0] += x ** 2 * Y[i]
        Y_mat[1][0] += x * Y[i]
        Y_mat[2][0] += Y[i]
    a, b, c = np.linalg.solve(M, Y_mat)
    return a, b, c


# Funkcja do obliczania wartości funkcji kwadratowej
def f1(x, a, b, c):
    return a * x ** 2 + b * x + c


# Funkcja do obliczania całki za pomocą metody prostokątów
def calkowanie(a, b, n, q, w, e):
    h = (b - a) / n
    c = 0
    for i in range(n):
        x = a + i * h
        c += f1(x, q, w, e) * h
    return c


a, b, c = aproksymacja_f1(X_wiersz, Z_wiersz)

xM = np.linspace(min(X_wiersz), max(X_wiersz), 100)
plt.plot(xM, f1(xM, a, b, c), 'g-', label="aproksymacja")
plt.plot(X_wiersz, Z_wiersz, 'ro', label='punkty wejsciowe')
plt.axhline(0)
plt.grid()
plt.legend()
plt.show()

# Obliczanie całki
calka = 0
for i in range(0, len(X_wiersz) - 2, 2):
    a, b, c = aproksymacja_f1(X_wiersz[i:i + 3], Z_wiersz[i:i + 3])
    calka += calkowanie(X_wiersz[i], X_wiersz[i + 2], 100, a, b, c)

print("Calka = ", calka)
print(f'Wzór funkcji: f(x) = {a}*x^2 + {b}*x + {c}')
