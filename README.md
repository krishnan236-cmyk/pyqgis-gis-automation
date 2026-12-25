# pyqgis-gis-automation
Automated GIS workflows with GeoPandas + Rasterio - NDVI, buffers, maps
# 🗺️ PyQGIS - Geospatial Development with Python

Automated GIS workflows using GeoPandas + Rasterio. From vector analysis to remote sensing.

## 🎓 Certificate Completed
PyQGIS - Mastering Geospatial Development with Python

## 📍 Final Project: Real Tamil Nadu Map
![Tamil Nadu Map](map_real.png)
Real coordinates: Chennai (80.27, 13.08), Madurai, Coimbatore
Population-based symbology, real lat/lon 10-13°N, 77-80°E

## 🚀 What This Project Does

### 1. Vector GIS (GeoPandas)
- Create shapefiles from scratch
- Filter cities by population
- 5km buffer analysis
- Reproject CRS (EPSG:4326 → 3857)
- Add & update attribute fields

### 2. Raster GIS (Rasterio)
- Load DEM rasters, calculate stats
- Reclassify land cover
- Create new rasters + edit pixel blocks
- Files: `elevation.tif`, `new_raster.tif`

### 3. Automation
```bash
python automate.py
