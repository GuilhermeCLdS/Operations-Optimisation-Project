from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[3]
CONSUMPTION_DATA_FILE = PROJECT_DIR / "data" / "3-consumos-faturados-por-municipio-ultimos-10-anos.csv"
CAOP_DATA_FILE = PROJECT_DIR / "data" / "Continente_CAOP2025.gpkg"
NATURAL_EARTH_COUNTRIES_FILE = PROJECT_DIR / "data" / "natural_earth" / "ne_10m_admin_0_countries.shp"
EU_DEM_FILE = PROJECT_DIR / "data" / "eu_dem_dataset" / "eudem_dem_3035_europe.tif"
CACHE_DATA_DIR = PROJECT_DIR / "data" / "cache_data"
FIGURES_DIR = PROJECT_DIR / "version_1" / "figures"

YEAR = 2024
MONTH = 7
PRINT_REPORT = False
COUNTRY_NAME = "Portugal"
RES = 0.01
RECALC_ELEV = False
MAINLAND_ONLY = True
