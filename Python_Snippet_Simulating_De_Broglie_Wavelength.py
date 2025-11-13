import numpy as np
import matplotlib.pyplot as plt

h = 6.626e-34  # Planck's constant
m_e = 9.109e-31  # Electron mass
v_e = 1e6  # Electron velocity (m/s)
p = m_e * v_e
lambda_e = h / p

# Plot wavelength scale
x = np.linspace(0, 1e-9, 1000)  # Atomic scale
wave = np.sin(2 * np.pi * x / lambda_e)
plt.plot(x * 1e9, wave)  # nm scale
plt.xlabel('Position (nm)')
plt.ylabel('Wave Amplitude')
plt.title('De Broglie Wave for Electron')
plt.show()
