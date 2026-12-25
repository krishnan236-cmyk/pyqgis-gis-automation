import geopandas as gpd

print("=== AUTOMATED GIS TASK ===")

# 1. Load
gdf = gpd.read_file("cities.shp")
print(f"1. Loaded {len(gdf)} cities")

# 2. Select big cities
big = gdf[gdf['population'] > 2000000]
print(f"2. Big cities: {list(big['name'])}")

# 3. Buffer 5km - need projected CRS first
gdf_proj = gdf.to_crs("EPSG:3857")
gdf_proj['buffer'] = gdf_proj.geometry.buffer(5000)
print("3. Buffer 5km created")

# 4. Add zipcode field
gdf['zipcode'] = [600001, 625001, 641001]
print("4. Zipcode field added")

# 5. Reproject to WGS84
gdf_wgs = gdf.to_crs("EPSG:4326")
print("5. Reprojected to EPSG:4326")

# 6. Export all
gdf_wgs.to_file("final_automated.shp")
big.to_file("big_cities.shp")
print("\nSaved final_automated.shp + big_cities.shp")
print("AUTOMATION DONE - 6 tasks in 1 click!")