import geopandas as gpd


class AnalysisEngine:

    def __init__(self, barangays_gdf, settlements_gdf):
        self.barangays = barangays_gdf
        self.settlements = settlements_gdf

    def count_buildings_by_barangay(self):

        barangays = self.barangays.copy()
        settlements = self.settlements.copy()

        # CRS alignment
        if barangays.crs != settlements.crs:
            settlements = settlements.to_crs(barangays.crs)

        # Spatial join
        joined = gpd.sjoin(
            settlements,
            barangays,
            how="left",
            predicate="within"
        )

        print("\nSpatial Join Validation")
        print("Total Buildings:", len(settlements))
        print("Matched:", joined["BRGY_NAME"].notna().sum())
        print("Unmatched:", joined["BRGY_NAME"].isna().sum())

        counts = (
            joined.groupby("BRGY_NAME")
            .size()
            .reset_index(name="Building_Count")
        )

        result = barangays.merge(
            counts,
            on="BRGY_NAME",
            how="left"
        )

        result["Building_Count"] = result["Building_Count"].fillna(0).astype(int)

        return result

    def district_statistics(self, result):

        return (
            result.groupby("DISTRICT")
            .agg(
                Population=("TOTPOP2020", "sum"),
                Building_Count=("Building_Count", "sum"),
                Avg_Poverty=("PovertyIncedence__2023", "mean")
            )
            .reset_index()
        )

    def top_barangays(self, result, n=10):
        return result.sort_values("Building_Count", ascending=False).head(n)

    def hotspot_barangays(self, result, n=20):

        hotspot = result.copy()

        hotspot["Building_Poverty_Index"] = (
            hotspot["Building_Count"] * hotspot["PovertyIncedence__2023"]
        )

        return hotspot.sort_values(
            "Building_Poverty_Index",
            ascending=False
        ).head(n)