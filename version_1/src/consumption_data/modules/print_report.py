from src.consumption_data.modules.read_energy_data import consumption_data, consumption_data_filtered, consumption_data_mask, total_energy_before_mask, total_energy_after_mask
from src.consumption_data.modules.process_data import energy
from src.global_parameters.global_parameters import PRINT_REPORT


# Info about the dataset
if __name__ == "__main__":
    
    if PRINT_REPORT == True:

        print(energy)


        print(consumption_data_filtered.groupby("Year")["Month"].unique())
        print(consumption_data_filtered.groupby(["Year", "Month"])["coddistritoconcelho"].nunique().to_string())
        print(consumption_data_filtered.groupby(["Year", "Month"])["Energia Ativa"].sum().to_string())

        print("Headers")
        print(consumption_data.columns.tolist())                         # print first row, containing the headers
        print("")
        print("Shape of data")
        print(consumption_data.shape)
        print("")
        print("columns, types and non-null counts together")
        consumption_data.info()
        print("")
        print("Unique municipalities")
        print(consumption_data["Municipality"].nunique())
        print("")
        print("Unique municipality codes")
        print(consumption_data["coddistritoconcelho"].nunique())
        print("")
        print("Unique code and name pairs")
        print(consumption_data[["coddistritoconcelho", "Municipality"]].drop_duplicates().shape[0])
        print("")
        print("Municipalities per district")
        print(consumption_data.groupby(["coddistrito", "District"])["coddistritoconcelho"].nunique())
        print("")
        print("All municipality codes and names")
        print(consumption_data[["coddistrito", "coddistritoconcelho", "Municipality"]].drop_duplicates().sort_values("coddistritoconcelho").to_string())
        print("")
        print("Real municipalities")
        print(consumption_data.loc[~consumption_data_mask, "coddistritoconcelho"].nunique())
        print("")
        percent_difference_after_filtering = 100 - total_energy_after_mask.sum()/total_energy_before_mask.sum() * 100
        print(f"{percent_difference_after_filtering}% of energy in filtered categories")
        
# Findings:
# Expected 278 municipalities but got 296 instead. 
# Realised this is due to placeholders where power could not be attributed to a municipality.
# They make up ~1.2% of the total energy, so I (Guilherme) decided to just remove them from the data.