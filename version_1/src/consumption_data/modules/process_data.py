from src.consumption_data.modules.read_energy_data import consumption_data_filtered
from src.global_parameters.global_parameters import YEAR, MONTH


def consumption_per_time(year:int, month: int = None):
    
    # Data per year:
    if month is None:
    
        energy_per_year = consumption_data_filtered.groupby(["Municipality", 'Year'])["Energia Ativa"].sum()
        energy = energy_per_year.loc[:, year]
    
    if month is not None:
        energy_per_month = consumption_data_filtered.groupby(["Municipality", 'Year', 'Month'])["Energia Ativa"].sum()
        
        energy = energy_per_month.loc[:, year, month]
    
    return energy
    

energy = consumption_per_time(year = YEAR,
                              month = MONTH)

