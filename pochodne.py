import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt('139409.dat')
x = data[:, 0]
y = data[:, 1]
z = data[:, 2]
num_points = min(20, len(x))
dz_dy = np.zeros(num_points)

for i in range(num_points):
    if 0 < i < num_points - 1:
        dz_dy[i] = (z[i+1] - z[i-1]) / (y[i+1] - y[i-1])
    else:
        if i == 0:
            dz_dy[i] = (z[i+1] - z[i]) / (y[i+1] - y[i])
        elif i == num_points - 1:
            dz_dy[i] = (z[i] - z[i-1]) / (y[i] - y[i-1])

# Sprawdzenie monotoniczności
monotonicity = []
for i in range(num_points):
    if dz_dy[i] > 0:
        monotonicity.append("Rosnąca")
    elif dz_dy[i] < 0:
        monotonicity.append("Malejąca")
    else:
        monotonicity.append("Stała")

for i in range(num_points):
    print(f'Dla punktu {i + 1}: Pochodna = {dz_dy[i]:.4f}, Monotoniczność = {monotonicity[i]}')

x_scaled = np.linspace(0, 1, num_points)
plt.figure()
plt.plot(x_scaled, dz_dy, 'go', markerfacecolor='green', markersize=5, label='Pochodne')
plt.plot(x_scaled, z[:num_points], 'bo', markerfacecolor='red', markersize=5, label='Dane')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Pochodne i Monotoniczność')
plt.legend(loc='upper left')
plt.show()
