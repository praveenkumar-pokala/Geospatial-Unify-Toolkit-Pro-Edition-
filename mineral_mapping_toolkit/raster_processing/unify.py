import rasterio
from rasterio.warp import reproject, Resampling
import numpy as np
import logging

def unify_raster_grid(ref_raster, input_raster, output_path, resampling="bilinear", mask_to_ref=True):
    """Align input raster to reference grid (CRS, extent, transform)."""
    logging.info(f"Aligning {input_raster} → {output_path}")
    with rasterio.open(ref_raster) as ref, rasterio.open(input_raster) as src:
        if src.crs != ref.crs:
            logging.warning(f"CRS mismatch: {src.crs} → {ref.crs}")
        dst_meta = ref.meta.copy()
        dst_data = np.empty((ref.height, ref.width), dtype=np.float32)
        reproject(
            source=rasterio.band(src, 1),
            destination=dst_data,
            src_transform=src.transform,
            src_crs=src.crs,
            dst_transform=ref.transform,
            dst_crs=ref.crs,
            resampling=getattr(Resampling, resampling),
        )
        if mask_to_ref:
            ref_data = ref.read(1)
            nodata = ref.nodata if ref.nodata is not None else np.nan
            dst_data[np.isnan(ref_data)] = nodata
        with rasterio.open(output_path, "w", **dst_meta) as dst:
            dst.write(dst_data, 1)
    logging.info(f"✅ Unified raster saved: {output_path}")
