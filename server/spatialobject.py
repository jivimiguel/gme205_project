class SpatialObject:

    def area(self):
        if not hasattr(self, "geometry"):
            raise ValueError("Geometry not found")
        return self.geometry.area

    def centroid(self):
        if not hasattr(self, "geometry"):
            raise ValueError("Geometry not found")
        return self.geometry.centroid

    def bounds(self):
        if not hasattr(self, "geometry"):
            raise ValueError("Geometry not found")
        return self.geometry.bounds