import numpy as np

def transmission(E, V0, a, m=9.109e-31, hbar=1.055e-34):
    kappa = np.sqrt(2 * m * (V0 - E) * 1.602e-19) / hbar  # eV to J
    prefactor = 16 * (E / V0) * (1 - E / V0)
    if kappa * a > 1:
        T = prefactor * np.exp(-2 * kappa * a)
    else:
        k = np.sqrt(2 * m * E * 1.602e-19) / hbar
        T = 1 / (1 + ((k**2 + kappa**2)**2 / (4 * k**2 * kappa**2)) * np.sinh(kappa * a)**2)
    return T

# Example: Vary E from 0.1 to 0.9 V0, a=1nm
V0 = 5  # eV
a = 1e-9  # m
Es = np.linspace(0.1*V0, 0.9*V0, 10)
Ts = [transmission(E, V0, a) for E in Es]
print("E/V0 | T")
for i in range(len(Es)):
    print(f"{Es[i]/V0:.1f} | {Ts[i]:.2e}")

# Plot for visualization
plt.plot(Es/V0, Ts, 'o-')
plt.xlabel('E/V0')
plt.ylabel('Transmission T')
plt.title('Tunneling Probability vs Energy Ratio')
plt.yscale('log')
plt.show()
