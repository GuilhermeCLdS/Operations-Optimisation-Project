import geopandas as gpd

from src.global_parameters.global_parameters import CAOP_DATA_FILE
from src.consumption_data.modules.read_energy_data import consumption_data_filtered
from src.consumption_data.modules.CAOP_reader import municipalities, municipalities_coordinates

print(gpd.list_layers(CAOP_DATA_FILE))

print(municipalities.head())
print(municipalities.crs)
print(f"There are {len(municipalities)} municipalities")
print(municipalities["dtmn"].dtype)

codes_consumption = set(consumption_data_filtered["coddistritoconcelho"])
codes_caop = set(municipalities["dtmn"])

print("In consumption data but not in CAOP:", len(codes_consumption - codes_caop), codes_consumption - codes_caop)
print("In CAOP but not in consumption data:", len(codes_caop - codes_consumption), codes_caop - codes_consumption)

print(municipalities_coordinates)
