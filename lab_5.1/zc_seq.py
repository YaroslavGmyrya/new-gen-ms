import numpy as np
import matplotlib.pyplot as plt

N = 63
u = 25
shift = 10

n = np.arange(N)
zc = np.exp(-1j * np.pi * u * n * (n + 1) / N)
shifted = np.roll(zc, shift)

corr = []
for lag in range(N):
    value = np.sum(shifted * np.conj(np.roll(zc, lag)))
    corr.append(abs(value) / N)

plt.figure()
plt.scatter(zc.real, zc.imag)
plt.title("Zadoff-Chu")
plt.show()

plt.figure()
plt.plot(corr)
plt.title("Autocorrelation")
plt.xlabel("lag")
plt.show()