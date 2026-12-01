import pandas as pd

from src.consumption_data.modules.CAOP_reader import municipalities_coordinates, municipalities
from src.consumption_data.modules.process_data import consumption_per_time, consumption_data_filtered



def energy_consumption_coordinates(year: int, month: int = None):
    energy_per_municipality_in_time = consumption_per_time(year, month).reset_index()

    merged_data = pd.merge(energy_per_municipality_in_time.assign(name_key = energy_per_municipality_in_time["Municipality"].str.lower()),
                           municipalities_coordinates.assign(name_key = municipalities_coordinates["municipio"].str.lower()),
                           on = "name_key",
                           how = "left",
                           validate = "one_to_one")
    return merged_data
