import numpy as np
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "plant_info"

df_linkages = pd.read_csv(DATA_DIR / "JRC_OPEN_LINKAGES.csv")
df_performace = pd.read_csv(DATA_DIR / "JRC_OPEN_PERFORMANCE.csv")
df_temporal = pd.read_csv(DATA_DIR / "JRC_OPEN_TEMPORAL.csv")
df_units = pd.read_csv(DATA_DIR / "JRC_OPEN_UNITS.csv")

"""
Linkage - contains the IDs of the power plant
Performance - contains information regarding energy production
Temporal - contains info regrading yearly statistics for a subset of units 
Units - name, location and other managerial information about the power plant
Important file is Units and Temporal
"""

"""Data set contains
    eic_c, name_p, name_g, capacity_p, capacity_g,type_g,lat,lon,country,NUTS2,status_g
"""

# Create a dictionary that contain the most imporatant aspects of the 4 cvs documents
# The documentation of th contents of the dictionary will be presented in a small text doc


def extract_data(country_name):

    df_data = df_units[df_units["country"].str.strip() == country_name].copy()

    initial_count = len(df_data)
    # Filter for decomissioned plants
    df_data = df_data[df_data["status_g"].str.strip() != "DECOMMISSIONED"]

    # Remove plants with missing information
    df_data = df_data.dropna(subset=["eic_p", "name_p", "status_g", "lat", "lon"])


    filtered_count = len(df_data)

    # Group generating units by production plant
    df_data_grouped = df_data.groupby(
        "eic_p",
        as_index=False
    ).agg({

        "name_p": "first",

        # Preserve individual generator IDs and names
        "eic_g": lambda x: list(x.dropna().unique()),
        "name_g": lambda x: list(x.dropna().unique()),
        "capacity_p": "first",
        "capacity_g": "sum",
        "type_g": "first",
        "lat": "first",
        "lon": "first",
        "country": "first",
        "NUTS2": "first",
        "status_g": "first"
    })

    plants = df_data_grouped
    # Display statistics
    """If you would like some statistics uncomment tha lines"""
    #rint(f"Initial generating units: {initial_count}")
    #print(f"Units after filtering: {filtered_count}")
    #print(f"Final individual power plants: {len(plants)}")
    #print(f"Generating units combined: {filtered_count - len(plants)}")

    return plants

"""To do, add the carbon dioxide emisions if we condider it part of the trade off, as a cost """

