import geopandas as gpd

from src.global_parameters.global_parameters import CAOP_DATA_FILE

print(gpd.list_layers(CAOP_DATA_FILE))