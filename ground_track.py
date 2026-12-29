import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Constants
EARTH_RADIUS = 6378.137  # km

# Austin, Texas
target_lat = np.deg2rad(30.267)
target_lon = np.deg2rad(-97.743)

ground_track = pd.read_csv(
    "output/GroundTrackReport.txt",
    sep=r"\s+"
)

states = pd.read_csv(
    "output/OrbitStateReport.txt",
    sep=r"\s+"
)

# Extract ground track
epoch = ground_track["Sat.A1ModJulian"].to_numpy()
latitude = ground_track["Sat.Earth.Latitude"].to_numpy()
longitude = ground_track["Sat.Earth.Longitude"].to_numpy()

# Extract Cartesian state
x = states["Sat.EarthMJ2000Eq.X"].to_numpy()
y = states["Sat.EarthMJ2000Eq.Y"].to_numpy()
z = states["Sat.EarthMJ2000Eq.Z"].to_numpy()

# Calculate elapsed time in days
time = epoch - epoch[0]

def plotGroundTrack(time, latitude, longitude):
    tracks = [
        (time <= 97 / (24 * 60), "Spacecraft Ground Track — One Orbit (~97 min)"),
        (time <= 1, "Spacecraft Ground Track — One Day"),
        (time <= 30, "Spacecraft Ground Track — Thirty Days"),
    ]   

    for mask, title in tracks:
        plt.figure(figsize=(12, 6))
        plt.plot(longitude[mask], latitude[mask], linewidth=0.5)

        plt.xlabel("Longitude (deg)")
        plt.ylabel("Latitude (deg)")
        plt.title(title)
        plt.grid()
        plt.xlim(-180, 180)
        plt.ylim(-90, 90)
        plt.show()