import numpy as np
from matplotlib.patches import PathPatch
from matplotlib.path import Path
from shapely.geometry import Polygon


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
