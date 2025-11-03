import os, logging
from mineral_mapping_toolkit.raster_processing.reproject import reproject_raster
from mineral_mapping_toolkit.raster_processing.unify import unify_raster_grid
from tqdm import tqdm

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

os.makedirs("data/interim", exist_ok=True)

TARGET_CRS = "EPSG:32644"
TARGET_RES = 25

raw_files = {
    "dem": "data/raw/dem_contours.tif",
    "mag": "data/raw/mag.grd",
    "grav": "data/raw/grav.grd",
    "em": "data/raw/em.grd"
}

logging.info("🚀 Starting spatial unification pipeline")

# Step 1: Reproject DEM (reference grid)
reproject_raster(raw_files["dem"], "data/interim/dem_25m.tif", TARGET_CRS, TARGET_RES)

# Step 2: Align all other rasters
for key in tqdm(["mag", "grav", "em"], desc="Aligning rasters"):
    unify_raster_grid("data/interim/dem_25m.tif", raw_files[key], f"data/interim/{key}_25m.tif")

logging.info("🎯 Spatial unification complete. Files ready in data/interim/")
