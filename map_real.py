import geopandas as gpd
from shapely.geometry import Point
import matplotlib.pyplot as plt

# Real coordinates: Chennai, Madurai, Coimbatore
data = {
    'name': ['Chennai', 'Madurai', 'Coimbatore'],
    'population': [5000000, 1500000, 1700000],
    'geometry': [Point(80.27, 13.08), Point(78.12, 9.92), Point(76.96, 11.01)]
}
gdf = gpd.GeoDataFrame(data, crs="EPSG:4326")
gdf.to_file("real_cities.shp")
print(gdf[['name', 'geometry']])

fig, ax = plt.subplots(figsize=(8, 6))
gdf.plot(ax=ax, color='red', markersize=gdf['population']/30000, edgecolor='black')
for x, y, name in zip(gdf.geometry.x, gdf.geometry.y, gdf['name']):
    ax.text(x+0.05, y+0.05, name, fontsize=12, fontweight='bold')

ax.set_title("Real Tamil Nadu Cities - Population Map", fontsize=14, fontweight='bold')
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
plt.grid(True)
plt.savefig("map_real.png", dpi=150)
print("Saved map_real.png")