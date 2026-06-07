import matplotlib.pyplot as plt
import geopandas as gpd


class MapGenerator:

    @staticmethod
    def _base_map(
        gdf,
        column,
        title,
        legend_label,
        output_file,
        cmap,
        annotate=False
    ):

        fig, ax = plt.subplots(
            figsize=(12, 12)
        )

        gdf.plot(
            column=column,
            cmap=cmap,
            scheme="NaturalBreaks",
            k=5,
            linewidth=0.2,
            edgecolor="black",
            legend=True,
            ax=ax
        )
        
        leg = ax.get_legend()

        if leg:
            leg.set_title(legend_label)
            
        # Optional labels
        if annotate:

            top = gdf.nlargest(
                10,
                column
            )

            for _, row in top.iterrows():

                if row.geometry.is_empty:
                    continue

                centroid = row.geometry.centroid

                ax.annotate(
                    row["BRGY_NAME"],
                    xy=(
                        centroid.x,
                        centroid.y
                    ),
                    fontsize=6
                )

        ax.set_title(
            title,
            fontsize=16,
            fontweight="bold",
            pad=15
        )

        ax.set_axis_off()

        plt.savefig(
            output_file,
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

    @staticmethod
    def building_count_map(gdf):

        MapGenerator._base_map(
            gdf=gdf,
            column="Building_Count",
            title="Informal Settlement Houses Concentration\nCity of Manila",
            legend_label="Number of Informal Settlement Houses",
            output_file="output/map_informal_settlement_houses_count.png",
            cmap="OrRd",
            annotate=True
        )

    @staticmethod
    def poverty_map(gdf):

        MapGenerator._base_map(
            gdf=gdf,
            column="PovertyIncedence__2023",
            title="Poverty Incidence (2023)\nCity of Manila",
            legend_label="Poverty Incidence (%)",
            output_file="output/map_poverty_incidence.png",
            cmap="Reds",
            annotate=False
        )

    @staticmethod
    def hotspot_map(gdf):

        MapGenerator._base_map(
            gdf=gdf,
            column="Building_Poverty_Index",
            title="Informal Settlement Houses-Poverty Hotspots\nCity of Manila",
            legend_label="Informal Settlement-Poverty Index",
            output_file="output/map_hotspots.png",
            cmap="Purples",
            annotate=True
        )