from matplotlib import pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path
import pandas as pd
import numpy as np
import geopandas as gpd
import os
import rasterio
from rasterio.mask import mask
import shapely
from shapely.geometry import Point, Polygon
from pyproj import Transformer


def plot_country(ax, country_name="Portugal", mainland_only=True):
    """
    Add country outlines to a matplotlib axis
    """
    # get all continents
    map_path = os.path.join("natural_earth", "ne_10m_admin_0_countries.shp")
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


def create_grid(country, res=1.0):
    min_lon, min_lat, max_lon, max_lat = country.total_bounds
    centre_lon, centre_lat = 0.5 * (max_lon + min_lon), 0.5 * (max_lat + min_lat)
    N_lon, N_lat = int((max_lon - min_lon) / res), int((max_lat - min_lat) / res)
    lon_grid = np.linspace(centre_lon - 0.5*res*N_lon, centre_lon + 0.5*res*N_lon, N_lon+1)
    lat_grid = np.linspace(centre_lat - 0.5*res*N_lat, centre_lat + 0.5*res*N_lat, N_lat+1)
    
    print(f"Creating grid of size {len(lon_grid)}/{len(lat_grid)}...")
    lonlon, latlat = np.meshgrid(lon_grid, lat_grid)
    coords = np.column_stack((lonlon.ravel(), latlat.ravel()))
    print("Grid created.")

    print("Masking points...")
    polygon = country["geometry"].iloc[0]
    shapely.prepare(polygon)
    points = shapely.points(coords[:, 0], coords[:, 1])
    country_mask = shapely.contains(polygon, points)
    coords_inside = coords[country_mask]
    print(f"Masked {len(coords) - country_mask.sum()} points")

    return coords_inside


def get_elevations(coords, dem_path=None):
    if dem_path is None:
        dem_path = os.path.join("EU_DEM dataset", "eudem_dem_3035_europe.tif")

    print(f"Calculating elevations for {coords.shape[0]} points...")
    with rasterio.open(dem_path) as dem:
        transformer = Transformer.from_crs(
            "EPSG:4326",
            dem.crs,
            always_xy=True
        )
    
        x, y = transformer.transform(coords[:, 0], coords[:, 1])
        elevations = np.array([v[0] for v in dem.sample(zip(x, y))])
        print("Calculated elevations.")

    return elevations


def plot_elevations(ax, xyz_coords, country=None):
    sc = ax.scatter(xyz_coords[:, 0], xyz_coords[:, 1], c=xyz_coords[:, 2], cmap="terrain")

    if country is not None:
        polygon = country["geometry"].iloc[0]

        if type(polygon) == Polygon:
            patch = PathPatch(
                Path.make_compound_path(
                    Path(np.asarray(polygon.exterior.coords))
                ),
                transform=ax.transData
            )
        else:
            patch = PathPatch(
                Path.make_compound_path(
                    *[Path(np.asarray(p.exterior.coords)) for p in polygon.geoms]
                ),
                transform=ax.transData
            )

        sc.set_clip_path(patch)
    
    ax.figure.colorbar(sc, ax=ax, label="Elevation (m)")



if __name__ == "__main__":

    country_name = "Portugal"
    res = 0.01
    recalc_elev = False
    mainland_only = True

    cache_filename = os.path.join("cache_data", f"xyz_coords_{country_name}_res={res}_deg.npy")
    fig_filename = os.path.join("figures", f"terrain_map_{country_name}_res={res}_deg.png")

    fig, ax = plt.subplots()
    country = plot_country(ax, country_name=country_name, mainland_only=mainland_only)

    if os.path.exists(cache_filename) and not recalc_elev:
        xyz_coords = np.load(cache_filename)
    else:
        xy_coords_inside = create_grid(country, res=res)
        elevations = get_elevations(xy_coords_inside)

        np_xy_coords = np.array(xy_coords_inside)
        zz = np.array(elevations).reshape(-1, 1)

        xyz_coords = np.concat((np_xy_coords, zz), axis=1)
        np.save(cache_filename, xyz_coords)

    plot_elevations(ax, xyz_coords, country=country)

    plt.savefig(fig_filename)
    plt.show()