import numpy as np
import matplotlib.pyplot as plt

dane = np.loadtxt("139409.dat")
y = dane[:, 0]
x = dane[:, 1]
z = dane[:, 2]

N = int(np.sqrt(len(y)))
M = int(len(y) / N)

wiersze_z = [z[i * M:(i + 1) * M] for i in range(N)]
wiersze_x = [x[i * M:(i + 1) * M] for i in range(N)]

odchylenia = [np.std(wiersz) for wiersz in wiersze_z]

max_odchylenie = np.argmax(odchylenia)

# wiersz do interpolacji
X_wiersz = wiersze_x[max_odchylenie]
Z_wiersz = wiersze_z[max_odchylenie]


# Funkcja do interpolacji Lagrange
def inter_lag(x, y):
    d0 = y[0] / ((x[0] - x[1]) * (x[0] - x[2]))
    d1 = y[1] / ((x[1] - x[0]) * (x[1] - x[2]))
    d2 = y[2] / ((x[2] - x[0]) * (x[2] - x[1]))

    a = d0 + d1 + d2
    b = d0 * (-x[1] - x[2]) + d1 * (-x[0] - x[2]) + d2 * (-x[0] - x[1])
    c = d0 * (-x[1] * (-x[2])) + d1 * (-x[0] * (-x[2])) + d2 * (-x[0] * (-x[1]))
    return a, b, c


# funkcja do obliczania wartości funkcji kwadratowej
def f(a, b, c, x):
    return a * x * x + b * x + c


# Metoda prostokatow
def calkaW(a, b, n, q, w, e):
    h = (b - a) / n
    c = 0
    for i in range(n):
        x = a + i * h
        c += f(q, w, e, x) * h
    return c


def interpoluj_wiersz(X, Z):
    plt.figure(figsize=(10, 6))
    calka = 0
    funkcje_kwadratowe = []
    przedzialy = []

    for i in range(0, len(X) - 3, 2):
        a, b, c = inter_lag(X[i:i + 3], Z[i:i + 3])
        funkcje_kwadratowe.append((a, b, c))
        przedzialy.append((X[i], X[i + 2]))

        calka_przedzialu = calkaW(X[i], X[i + 2], 100, a, b, c)
        print(f"Funkcja kwadratowa w przedziale {X[i]}-{X[i+2]}: {a}x^2 + {b}x + {c}")
        print(f"Całka dla funkcji w przedziale {X[i]}-{X[i+2]}: {calka_przedzialu}")
        calka += calka_przedzialu

    print("Całkowita wartość całki: ", calka)

    # rysowanie wykresów funkcji kwadratowych dla poszczególnych przedziałów
    for i, (a, b, c) in enumerate(funkcje_kwadratowe):
        przedzial = przedzialy[i]
        xp = np.linspace(przedzial[0], przedzial[1], 100)
        plt.plot(xp, f(a, b, c, xp), color='red')

    plt.plot(X, Z, 'bo', label="Punkty wejściowe")
    plt.title('Interpolacja Lagrangea dla wiersza z największym odchyleniem')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.axhline(0)
    plt.legend()
    plt.show()


interpoluj_wiersz(X_wiersz, Z_wiersz)
