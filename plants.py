import numpy as np

# Same NDVI from before
red = np.array([[50, 60, 70],[80, 90, 100],[60, 70, 80]], dtype=float)
nir = np.array([[120, 130, 140],[150, 160, 170],[130, 140, 150]], dtype=float)
ndvi = (nir - red) / (nir + red)

# Computer Vision: Threshold NDVI > 0.3 = Plant, else = Not Plant
plants = ndvi > 0.3
print("NDVI:")
print(np.round(ndvi, 2))
print("\nPlants Detected (True = Plant):")
print(plants)
print(f"\nPlants: {plants.sum()} / {plants.size} pixels = {plants.mean()*100:.0f}% vegetation")

# Visual map
for row in plants:
    print(' '.join(['??' if x else '?' for x in row]))

print("\nLecture 37 done - ALL THEORY DONE!")