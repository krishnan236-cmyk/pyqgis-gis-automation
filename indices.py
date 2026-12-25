import numpy as np

# Simulate Red and NIR bands (like Sentinel-2 satellite)
red = np.array([[50, 60, 70],[80, 90, 100],[60, 70, 80]], dtype=float)
nir = np.array([[120, 130, 140],[150, 160, 170],[130, 140, 150]], dtype=float)

# 1. NDVI = (NIR - Red) / (NIR + Red) - Lecture 36
ndvi = (nir - red) / (nir + red)
print("NDVI (Vegetation Index):")
print(np.round(ndvi, 2))
print(f"Mean NDVI: {ndvi.mean():.2f} - Healthy vegetation!")

# 2. Zonal Statistics - Lecture 35: Mean NDVI per zone
# Zone 1 = top row, Zone 2 = rest
print(f"\nZone 1 (top) mean NDVI: {ndvi[0,:].mean():.2f}")
print(f"Zone 2 (bottom) mean NDVI: {ndvi[1:,:].mean():.2f}")
print("\nLecture 35 + 36 done!")