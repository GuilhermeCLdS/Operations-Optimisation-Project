import numpy as np
import rasterio
from pyproj import Transformer

from src.global_parameters.global_parameters import EU_DEM_FILE


def get_elevations(coords, dem_path=None):
    if dem_path is None:
        dem_path = EU_DEM_FILE

    print(f"Calculating elevations for {coords.shape[0]} points...")
    with rasterio.open(dem_path) as dem:
        transformer = Transformer.from_crs(
            "EPSG:4326",
            dem.crs,
            always_xy=True
        )
    
        x, y = transformer.transform(coords[:, 0], coords[:, 1])
        elevations = np.array([v[0] for v in dem.sample(zip(x, y))])
        print("Calculated elevations.")

    return elevations
