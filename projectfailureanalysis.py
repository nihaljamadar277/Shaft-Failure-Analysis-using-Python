#failure analysis for shaft
import numpy as np
import matplotlib.pyplot as plt

print("SMART SHAFT DESIGN & FAILURE CHECKER")
print("-----------------------------------")

# Input values
T = float(input("Enter applied torque (N-mm): "))
d = float(input("Enter shaft diameter (mm): "))
allowable_stress = float(input("Enter allowable shear stress (MPa): "))

# Shear stress calculation
tau = (16 * T) / (np.pi * d**3)

# Factor of Safety
FoS = allowable_stress / tau

print("\nRESULTS")
print("-------")
print(f"Shear Stress = {tau:.2f} MPa")
print(f"Factor of Safety = {FoS:.2f}")

# Decision
if FoS >= 2:
    print("STATUS: Shaft design is SAFE")
else:
    print("STATUS: Shaft design is UNSAFE")

# Graph: Stress vs Diameter
diameters = np.linspace(10, 60, 50)
stress = (16 * T) / (np.pi * diameters**3)

plt.figure()
plt.plot(diameters, stress)
plt.xlabel("Shaft Diameter (mm)")
plt.ylabel("Shear Stress (MPa)")
plt.title("Shear Stress vs Shaft Diameter")
plt.grid(True)
plt.show()