import matplotlib.pyplot as plt

from src.map_visualisation.modules.plot_country import plot_country
from src.plant_loc_power.JRC_reader import extract_data


def plot_plant_locations(country_name="Portugal", mainland_only=True):
    plants = extract_data(country_name).to_dict("records")

    fig, ax = plt.subplots(figsize=(10, 8))
    plot_country(ax, country_name=country_name, mainland_only=mainland_only)
    ax.scatter(
        [plant["lon"] for plant in plants],
        [plant["lat"] for plant in plants],
        s=14,
        color="tab:red",
        edgecolors="white",
        linewidths=0.3,
        label=f"Power plants ({len(plants)})",
        zorder=3,
    )
    ax.set(
        title=f"Power plant locations in {country_name}",
        xlabel="Longitude",
        ylabel="Latitude",
    )
    ax.legend()
    fig.tight_layout()
    return fig, ax



"""After visualising the map I did a bit more research, the map is indeed true, showing the main power plant productions facilities
    35 in number
"""