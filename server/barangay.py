from spatialobject import SpatialObject

class Barangay(SpatialObject):

    def __init__(self, name, district, population, density, geometry):
        self.name = name
        self.district = district
        self.population = population
        self.density = density
        self.geometry = geometry

    def population_density(self):
        return self.density