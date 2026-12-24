import matplotlib.pyplot as plt
import numpy as np

NODAL_PRECESSION = 1.991e-7 # rad/s
EARTH_RADIUS = 6378137 # m
J2 = 1.08263e-3 # unitless
MU = 3.986e14 # m^3/s^2

altitude = np.arange(100e3, 1000e3, 100e3) # m

def calculate_inclination(h):
    a = EARTH_RADIUS + h

    numerator = -2 * NODAL_PRECESSION
    denominator = 3 * J2 * (np.sqrt(MU/a**3)) * (EARTH_RADIUS/a)**2
    i = np.acos(numerator / denominator)

    return i

inclination = calculate_inclination(altitude)
inclination = inclination * (180/np.pi) # radians to degrees

print("Altitude (km):", altitude / 1000)
print("Inclination (deg):", inclination)

plt.plot(altitude / 1000, inclination, 'b-o')
plt.xlabel("Orbital Altitude (km)")
plt.ylabel("Required Inclination (degrees)")
plt.title("Sun-Synchronous Orbit Inclination vs. Altitude")
plt.grid()
plt.show()