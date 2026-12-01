import geopandas as gpd

from src.global_parameters.global_parameters import NATURAL_EARTH_COUNTRIES_FILE


def plot_country(ax, country_name="Portugal", mainland_only=True):
    """
    Add country outlines to a matplotlib axis
    """
    # get all continents
    map_path = NATURAL_EARTH_COUNTRIES_FILE
    world = gpd.read_file(map_path).to_crs("EPSG:4326")

    # get country
    country = world[world["ADMIN"] == country_name].copy()

    # if country has multiple outlines, select only the largest one
    if mainland_only:
        mainland = country["geometry"].iloc[0]
        if mainland.geom_type == "MultiPolygon":
            mainland = max(mainland.geoms, key=lambda geom: geom.area)
        country.geometry = [mainland]

    # add country outline to plot
    country.dissolve().boundary.plot(ax=ax, color="black", linewidth=1.0)

    return country
