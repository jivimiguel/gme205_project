import os
import pandas as pd
import geopandas as gpd

from collection import SettlementCollection
from analysis import AnalysisEngine
from mapping import MapGenerator

# --------------------------------------------------
# OUTPUT FOLDER
# --------------------------------------------------

os.makedirs("output", exist_ok=True)

# --------------------------------------------------
# LOAD BARANGAYS
# --------------------------------------------------

print("Loading barangays...")

barangays = gpd.read_file("data/NCRBarangayBndry.shp")

barangays = barangays[
    barangays["CITYMUN"] == "City of Manila"
].copy()

print("Barangays:", len(barangays))

# --------------------------------------------------
# LOAD POVERTY DATA
# --------------------------------------------------

poverty = pd.read_csv("data/CityofManila_Poverty_Incidence.csv")

poverty = poverty[
    ["Municipality/City", "PovertyIncedence__2023"]
].copy()

# --------------------------------------------------
# STANDARDIZE NAMES
# --------------------------------------------------

barangays["POVERTY_AREA"] = barangays["SUB_CITYMU"].replace({
    "Tondo I/II": "Tondo",
    "Tondo I/Ii": "Tondo"
})

# --------------------------------------------------
# JOIN POVERTY
# --------------------------------------------------

barangays = barangays.merge(
    poverty,
    left_on="POVERTY_AREA",
    right_on="Municipality/City",
    how="left"
)

print("Barangays with poverty data:",
      barangays["PovertyIncedence__2023"].notna().sum())

# --------------------------------------------------
# LOAD BUILDINGS
# --------------------------------------------------

settlements = SettlementCollection.from_shapefile(
    "data/NCR_ISBF.shp"
)

print("Building Features:", settlements.count())

# --------------------------------------------------
# ANALYSIS
# --------------------------------------------------

engine = AnalysisEngine(
    barangays,
    settlements.gdf
)

result = engine.count_buildings_by_barangay()
district_stats = engine.district_statistics(result)
top10 = engine.top_barangays(result, n=10)
hotspots = engine.hotspot_barangays(result, n=20)

# --------------------------------------------------
# DERIVED FIELD (ONLY ONCE)
# --------------------------------------------------

result["Building_Poverty_Index"] = (
    result["Building_Count"] * result["PovertyIncedence__2023"]
)

# --------------------------------------------------
# OUTPUT
# --------------------------------------------------

district_stats.to_csv("output/district_statistics.csv", index=False)
top10.to_csv("output/top10_barangays.csv", index=False)
hotspots.to_csv("output/hotspot_barangays.csv", index=False)

result.to_file("output/manila_analysis.geojson", driver="GeoJSON")

# --------------------------------------------------
# MAPS
# --------------------------------------------------

MapGenerator.building_count_map(result)
MapGenerator.poverty_map(result)
MapGenerator.hotspot_map(result)

# --------------------------------------------------
# DONE
# --------------------------------------------------

print("\nAnalysis Complete")