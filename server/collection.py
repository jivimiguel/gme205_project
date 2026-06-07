import geopandas as gpd

class SettlementCollection:

    def __init__(self, gdf):
        self.gdf = gdf

    @classmethod
    def from_shapefile(cls, path):
        gdf = gpd.read_file(path)

        gdf = gdf[gdf["CITYMUN"] == "City of Manila"].copy()

        return cls(gdf)

    def count(self):
        return len(self.gdf)

    def bbox(self):
        return self.gdf.total_bounds

    def copy(self):
        return SettlementCollection(self.gdf.copy())