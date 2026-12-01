import os

import numpy as np
from matplotlib import pyplot as plt

from src.map_visualisation.modules.plot_country import plot_country
from src.map_visualisation.modules.create_grid import create_grid
from src.map_visualisation.modules.get_elevations import get_elevations
from src.map_visualisation.modules.plot_elevations import plot_elevations
from src.global_parameters.global_parameters import CACHE_DATA_DIR, FIGURES_DIR, COUNTRY_NAME, RES, RECALC_ELEV, MAINLAND_ONLY


if __name__ == "__main__":

    cache_filename = os.path.join(CACHE_DATA_DIR, f"xyz_coords_{COUNTRY_NAME}_res={RES}_deg.npy")
    fig_filename = os.path.join(FIGURES_DIR, f"terrain_map_{COUNTRY_NAME}_res={RES}_deg.png")

    fig, ax = plt.subplots()
    country = plot_country(ax, country_name=COUNTRY_NAME, mainland_only=MAINLAND_ONLY)

    if os.path.exists(cache_filename) and not RECALC_ELEV:
        xyz_coords = np.load(cache_filename)
    else:
        xy_coords_inside = create_grid(country, res=RES)
        elevations = get_elevations(xy_coords_inside)

        np_xy_coords = np.array(xy_coords_inside)
        zz = np.array(elevations).reshape(-1, 1)

        xyz_coords = np.concat((np_xy_coords, zz), axis=1)
        np.save(cache_filename, xyz_coords)

    plot_elevations(ax, xyz_coords, country=country)

    plt.savefig(fig_filename)
