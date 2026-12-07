import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from map_locations import plot_plant_locations
from JRC_reader import extract_data


def statiscs(data):

    """Extract the following
    1. Number of opertional power plants
    2. Total power generated in MW
    3. Display the numbers
    4. How many groups the production has
    5. Total capacity
    6. Name
    this will run given a pandas type data set
    """
    print(f"For Portugal, we have the following statistics regarding power generation:")
    print(f"There are {len(data)} in Portugal.")
    power = data["capacity_p"].sum()
    print(f"They produce a total of {power} MW of electricity.")

    return 0

if __name__ == "__main__":
    plot_plant_locations()
    statiscs(extract_data("Portugal"))
    plt.show()

