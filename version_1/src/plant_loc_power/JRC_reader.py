import numpy as np
import pandas as pd

df_linkages = pd.read_csv("data/plant_info/JRC_OPEN_LINKAGES.csv")
df_performace = pd.read_csv("data/plant_info/JRC_OPEN_PERFORMANCE.csv")
df_temporal = pd.read_csv("data/plant_info/JRC_OPEN_TEMPORAL.csv")
df_units = pd.read_csv("data/plant_info/JRC_OPEN_UNITS.csv")

"""
Linkage - contains the IDs of the power plant
Performance - contains information regarding energy production
Temporal - contains info regrading yearly statistics for a subset of units 
Units - name, location and other managerial information about the power plant

files of importance are performance, units and temporal
"""

# Create a dictionary that contain the most imporatant aspects of the 4 cvs documents
# The documentation of th contents of the dictionary will be presented in a small text doc


def extract_spain_data():

    df_spain = df_units[df_units["country"].str.strip() == "Spain"].copy()

    initial_count = len(df_spain)
    # Filter for decomissioned plants
    df_spain = df_spain[df_spain["status_g"].str.strip() != "DECOMMISSIONED"]

    # Remove plants with missing information
    df_spain = df_spain.dropna(subset=["eic_p", "name_p", "status_g", "lat", "lon"])


    filtered_count = len(df_spain)

    # Group generating units by production plant
    df_spain_grouped = df_spain.groupby(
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

    # Convert to list of dictionaries
    plants = df_spain_grouped.to_dict(orient="records")

    # Display statistics
    print(f"Initial generating units: {initial_count}")
    print(f"Units after filtering: {filtered_count}")
    print(f"Final individual power plants: {len(plants)}")
    print(f"Generating units combined: {filtered_count - len(plants)}")

    return plants

spain_plants = extract_spain_data()
