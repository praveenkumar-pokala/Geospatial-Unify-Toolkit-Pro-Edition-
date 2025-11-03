import rasterio
import logging

def read_raster(path):
    with rasterio.open(path) as src:
        return src.read(1), src.transform, src.crs, src.meta

def write_raster(path, data, meta):
    meta.update(dtype=str(data.dtype), count=1)
    with rasterio.open(path, "w", **meta) as dst:
        dst.write(data, 1)
    logging.info(f"Saved raster: {path}")
