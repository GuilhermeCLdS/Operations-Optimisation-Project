from src.consumption_data.modules.combine_coordinates_energy import energy_consumption_coordinates

data = energy_consumption_coordinates(2024)

print(data)
print(data.shape)                        # expect 278 rows
print(data["latitude"].isna().sum())     # expect 0 missing coordinates
