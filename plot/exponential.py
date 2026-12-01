import matplotlib
import matplotlib.pyplot as plt
import numpy as np

matplotlib.use("QtAgg")

x = np.linspace(0, 2* np.pi, 500)

y = np.exp(2 * np.pi * 1j * x)

fig = plt.figure(figsize = (9,7))
ax = fig.add_subplot(111, projection = "3d")

ax.plot(x, y.real, y.imag, color="teal", linewidth=2.5)

ax.plot(
    x,
    y.real,
    zs=-1.5,
    zdir="z",
    color="blue",
    alpha=0.3,
    linestyle="--",
    label="Re(f(x)) projection",
)
ax.plot(
    x,
    y.imag,
    zs=1.5,
    zdir="y",
    color="red",
    alpha=0.3,
    linestyle="--",
    label="Im(f(x)) projection",
)

ax.set_xlabel("X (Real Input)")
ax.set_ylabel("Y: Real Part Re(f(x))")
ax.set_zlabel("Z: Imaginary Part Im(f(x))")
ax.set_ylim(-1.5, 1.5)
ax.set_zlim(-1.5, 1.5)

ax.set_title("3D Plot of Real-to-Complex Function")
ax.legend()
plt.show()
