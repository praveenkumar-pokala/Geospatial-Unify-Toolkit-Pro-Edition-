import rasterio
from rasterio.warp import calculate_default_transform, reproject, Resampling
import logging

def reproject_raster(src_path, dst_path, dst_crs, dst_res):
    """Reproject raster to target CRS and resolution."""
    logging.info(f"Reprojecting {src_path} → {dst_crs}")
    with rasterio.open(src_path) as src:
        transform, width, height = calculate_default_transform(
            src.crs, dst_crs, src.width, src.height, *src.bounds, resolution=dst_res
        )
        kwargs = src.meta.copy()
        kwargs.update({
            "crs": dst_crs,
            "transform": transform,
            "width": width,
            "height": height
        })
        with rasterio.open(dst_path, "w", **kwargs) as dst:
            for i in range(1, src.count + 1):
                reproject(
                    source=rasterio.band(src, i),
                    destination=rasterio.band(dst, i),
                    src_transform=src.transform,
                    src_crs=src.crs,
                    dst_transform=transform,
                    dst_crs=dst_crs,
                    resampling=Resampling.bilinear,
                )
    logging.info(f"✅ Reprojected: {dst_path}")
