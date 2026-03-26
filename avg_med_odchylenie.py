import numpy as np

dane = np.loadtxt("139409.dat")
y = dane[:, 0]
x = dane[:, 1]
z = dane[:, 2]


def avg(y, z):
    ilosc = 1
    for i in range(1, len(y)):
        if y[i - 1] == y[i]:
            ilosc += 1
        if y[i - 1] != y[i]:
            break
    k = 0
    suma = 0

    for j in range(0, len(y), ilosc):
        for i in range(k, ilosc + k):
            suma += z[i]
        k += ilosc
        print("Dla y = ", y[k - ilosc], " Srednia = ", suma / ilosc)
        suma = 0
    return ilosc


ilosc = avg(y, z)


def mediana(y, z, ilosc):
    tmp = []
    k = 0
    poz = ilosc / 2
    l = 1
    for i in range(0, len(y), 21):
        for j in range(k, ilosc + k):
            tmp.append(z[j])
        tmp = sorted(tmp)
        l += 1
        k += ilosc
        print("Dla y = ", y[k - ilosc], " Mediana = ", tmp[10])
        tmp = []


mediana(y, z, ilosc)


def odchylenie(y, z, ilosc):
    tmp = []
    k = 0

    for i in range(0, len(y), 20):
        for j in range(k, ilosc + k):
            tmp.append(z[j - 1])
        k += ilosc
        suma = 0
        for j in range(0, ilosc):
            suma += tmp[j]
        avg = suma / ilosc

        ro = 0
        for s in range(0, 20):
            x = tmp[s]
            ro += (x - avg) ** 2
        ro = (ro / ilosc) ** (0.5)
        print("Dla y =", y[i], " Odchylenie standardowe =", ro)

        tmp = []


odchylenie(y, z, ilosc)
