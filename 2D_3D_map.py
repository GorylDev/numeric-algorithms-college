import matplotlib.pyplot as plt
from matplotlib import cm
import numpy as np

dane = np.loadtxt('139409.dat')

x = dane[:, 0]
y = dane[:, 1]
z = dane[:, 2]

fig = plt.figure()

# Wykres 3D
ax = fig.add_subplot(111, projection='3d')
surf = ax.plot_trisurf(x, y, z, cmap='plasma', alpha=1.0)
mappable = cm.ScalarMappable(cmap='plasma')
mappable.set_array(z)
fig.colorbar(mappable, ax=ax, label="Z")

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('z')
ax.set_title("Wizualizacja danych 3D")
ax.view_init(elev=45, azim=45)

# Wykres 2D
# ax = fig.add_subplot(111)
# contour = ax.tricontourf(x, y, z, cmap='plasma')
# fig.colorbar(contour, ax=ax, label="Z")
#
# ax.set_xlabel('x')
# ax.set_ylabel('y')
# ax.set_title("Wizualizacja danych 2D")

plt.show()

print("")
print("Poprawnie wygenerowano wizualizację danych.")
print("Program został wykonany przez: Mateusz Marcinkowski")
