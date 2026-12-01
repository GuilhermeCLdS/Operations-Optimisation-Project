import numpy as np
import shapely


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
