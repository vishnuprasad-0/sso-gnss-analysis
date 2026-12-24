import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Constants
PREDICTED_PRECESSION = 0.985647 # degrees per day

# Load GMAT output
elements = pd.read_csv(
    "output/OrbitElementsReport.txt",
    sep=r"\s+"
)

# Extract orbital elements
epoch = elements["Sat.A1ModJulian"].to_numpy()
sma = elements["Sat.Earth.SMA"].to_numpy()
ecc = elements["Sat.Earth.ECC"].to_numpy()
inc = elements["Sat.EarthMJ2000Eq.INC"].to_numpy()
raan = elements["Sat.EarthMJ2000Eq.RAAN"].to_numpy()
aop = elements["Sat.EarthMJ2000Eq.AOP"].to_numpy()
ta = elements["Sat.Earth.TA"].to_numpy()

states = pd.read_csv(
    "output/OrbitStateReport.txt",
    sep=r"\s+"
)

# Extract Cartesian state
x = states["Sat.EarthMJ2000Eq.X"].to_numpy()
y = states["Sat.EarthMJ2000Eq.Y"].to_numpy()
z = states["Sat.EarthMJ2000Eq.Z"].to_numpy()

vx = states["Sat.EarthMJ2000Eq.VX"].to_numpy()
vy = states["Sat.EarthMJ2000Eq.VY"].to_numpy()
vz = states["Sat.EarthMJ2000Eq.VZ"].to_numpy()

# Calculate elapsed time in days
time = epoch - epoch[0]

# Calculate percent error in nodal precession
measured_precession, _ = np.polyfit(time, raan, deg=1)
precession_pe = np.abs((measured_precession - PREDICTED_PRECESSION) / PREDICTED_PRECESSION) * 100
print(f"RAAN precession rate: {measured_precession:.6f} deg/day")
print(f"Expected rate:        {PREDICTED_PRECESSION} deg/day")
print(f"Percent Error: {precession_pe:.4f}%")

# Create subplots
fig, axes = plt.subplots(6, 1, figsize=(10, 14), sharex=True)

# Plot each orbital element
axes[0].plot(time, sma)
axes[0].set_ylabel("SMA (km)")
axes[0].set_title("Semi-Major Axis")

axes[1].plot(time, ecc)
axes[1].set_ylabel("Eccentricity")
axes[1].set_title("Eccentricity")

axes[2].plot(time, inc)
axes[2].set_ylabel("Inclination (deg)")
axes[2].set_title("Inclination")

axes[3].plot(time, raan)
axes[3].set_ylabel("RAAN (deg)")
axes[3].set_title("Right Ascension of Ascending Node")

axes[4].plot(time, aop)
axes[4].set_ylabel("AOP (deg)")
axes[4].set_title("Argument of Periapsis")

axes[5].plot(time, ta)
axes[5].set_ylabel("TA (deg)")
axes[5].set_title("True Anomaly")
axes[5].set_xlabel("Elapsed Time (days)")

# Formatting
for ax in axes:
    ax.grid(True)

plt.tight_layout()
plt.show()