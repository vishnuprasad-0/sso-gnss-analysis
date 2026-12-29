import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Constants
EARTH_RADIUS = 6378.137  # km
MAX_OFF_NADIR = 20.0 # deg

# Austin, Texas
target_lat = np.deg2rad(30.267)
target_lon = np.deg2rad(-97.743)

ground_track = pd.read_csv(
    "output/GroundTrackReport.txt",
    sep=r"\s+"
)

states = pd.read_csv(
    "output/EarthFixedState.txt",
    sep=r"\s+"
)

# Extract ground track
epoch = ground_track["Sat.A1ModJulian"].to_numpy()
latitude = ground_track["Sat.Earth.Latitude"].to_numpy()
longitude = ground_track["Sat.Earth.Longitude"].to_numpy()

# Extract Cartesian state
x = states["Sat.EarthFixed.X"].to_numpy()
y = states["Sat.EarthFixed.Y"].to_numpy()
z = states["Sat.EarthFixed.Z"].to_numpy()

# Calculate elapsed time in days
time = epoch - epoch[0]

def plotGroundTrack(time, latitude, longitude, access):
    tracks = [
        (time <= 97 / (24 * 60), "Spacecraft Ground Track — One Orbit (~97 min)"),
        (time <= 1, "Spacecraft Ground Track — One Day"),
        (time <= 30, "Spacecraft Ground Track — Thirty Days"),
        (access, "Spacecraft Austin Observation")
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

def revisitAnalysis(target_lat, target_lon, x, y, z):
    # Target position in Earth-fixed coordinates
    r_target = EARTH_RADIUS * np.array([
        np.cos(target_lat) * np.cos(target_lon),
        np.cos(target_lat) * np.sin(target_lon),
        np.sin(target_lat)
    ])

    # Spacecraft positions (Earth-fixed)
    r_sc = np.column_stack((x, y, z))

    # Line-of-sight vectors
    rho = r_target - r_sc

    # Range to target
    range_to_target = np.linalg.norm(rho, axis=1)

    # Unit vectors
    rho_hat = rho / range_to_target[:, None]
    nadir_hat = -r_sc / np.linalg.norm(r_sc, axis=1)[:, None]

    # Off-nadir angle
    cos_theta = np.sum(nadir_hat * rho_hat, axis=1)
    cos_theta = np.clip(cos_theta, -1.0, 1.0)

    off_nadir = np.rad2deg(np.arccos(cos_theta))

    return off_nadir

off_nadir = revisitAnalysis(target_lat, target_lon, x, y, z) 
access = off_nadir <= MAX_OFF_NADIR

plotGroundTrack(time, latitude, longitude, access)

# Validation checks
print("Number of spacecraft states:", len(x))
print("Number of ground track points:", len(latitude))

print("Minimum off-nadir angle:", np.min(off_nadir))
print("Maximum off-nadir angle:", np.max(off_nadir))
print("Number of access points:", np.sum(access))
print("Percentage of time with access:", np.mean(access) * 100)