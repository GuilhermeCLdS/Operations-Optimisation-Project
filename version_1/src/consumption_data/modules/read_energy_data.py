import pandas as pd
from src.global_parameters.global_parameters import CONSUMPTION_DATA_FILE


# Reading the consumption data from E-REDES Open Data Portal 
consumption_data = pd.read_csv(CONSUMPTION_DATA_FILE, sep = ";")

# Sum of energy in all categories
total_energy_before_mask = consumption_data.loc[:, "Energia Ativa"]
# Mask for "other" categories
consumption_data_mask = consumption_data["coddistritoconcelho"].str.endswith("--")
# Filtered energy without "other" categories
consumption_data_filtered = consumption_data[~consumption_data_mask]
# Sum of energy in filtered dataset
total_energy_after_mask = consumption_data_filtered.loc[:, "Energia Ativa"]

# Energy per Municipality:

energy_per_municipality = consumption_data_filtered.groupby("Municipality")["Energia Ativa"].sum()
