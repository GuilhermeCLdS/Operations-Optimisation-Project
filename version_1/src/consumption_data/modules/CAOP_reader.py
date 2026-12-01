import geopandas as gpd
import pandas as pd

from src.global_parameters.global_parameters import CAOP_DATA_FILE

municipalities = gpd.read_file(CAOP_DATA_FILE, layer = "cont_municipios")

centroids = municipalities.geometry.centroid
centroids_wgs84 = centroids.to_crs(epsg = 4326)

municipalities_coordinates = pd.DataFrame({
    "dtmn": municipalities["dtmn"],
    "municipio": municipalities["municipio"],
    "latitude": centroids_wgs84.y,
    "longitude": centroids_wgs84.x,
})
