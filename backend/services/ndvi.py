#backend/services/ndvi.py
import numpy as np, rasterio
from rasterio.mask import mask
from shapely.geometry import mapping

NDVI_BANDS = {"red": 2, "nir": 7} # Sentinel-2 band indices (0-based)
THRESHOLDS = [("bare_soil", 0.15), ("sparse", 0.40), ("healthy", 0.60), ("lush", 1.0)]

class NDVIService:
    def compute_ndvi(self, red, nir) -> np.ndarray:
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.clip(np.where((nir+red)!=0, (nir-red)/(nir+red), np.nan), -1, 1)

    def extract_field_stats(self, tiff_path: str, field_polygon) -> dict:
        with rasterio.open(tiff_path) as src:
            masked, _ = mask(src, [mapping(field_polygon)], crop=True, nodata=np.nan)
        
        ndvi = self.compute_ndvi(masked[NDVI_BANDS["red"]], masked[NDVI_BANDS["nir"]])
        valid = ndvi[~np.isnan(ndvi)]
        
        if not len(valid):
            return {"error": "No valid pixels possible cloud cover"}
            
        mean = float(np.mean(valid))
        score = min(100, max(0, int((mean + 0.2) / 1.2 * 100)))
        cat = next((c for c, hi in THRESHOLDS if mean <= hi), "lush")
        
        return {
            "ndvi_mean": round(mean, 4), 
            "health_score": score,
            "category": cat, 
            "std": round(float(np.std(valid)), 4),
            "pixel_count": len(valid)
        }

ndvi_service = NDVIService()