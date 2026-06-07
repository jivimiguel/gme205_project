# Identification of Informal Settlement House - Poverty Hotspots in the City of Manila Using Object-Oriented Geospatial Analysis

A Python-based geospatial analysis system that identifies informal settlement building concentrations and poverty hotspots in the City of Manila using an object-oriented GIS architecture.

The project integrates spatial data processing, attribute analysis, and hotspot detection using GeoPandas and custom OOP design patterns.

## Project Overview
This system analyzes the spatial relationship between:

- Informal settlement building footprints
- Barangay administrative boundaries
- Poverty incidence data

It produces insights on:

- Building density per barangay
- District-level spatial statistics
- Poverty-related hotspot areas

## System Architecture
The project follows an object-oriented geospatial structure:

- SpatialObject → Base class for geometry operations
- Barangay → Represents administrative spatial units
- Settlement → Represents building footprints
- SettlementCollection → Handles GeoDataFrame-based datasets
- AnalysisEngine → Performs spatial analysis and aggregation

## Workflow
1. Data Preparation
- Load barangay boundaries (Manila only)
- Load informal settlement building footprints
- Load poverty incidence data
- Standardize barangay naming
2. Spatial Analysis
- Spatial join: buildings within barangays
- Count buildings per barangay
- Aggregate district-level statistics
3. Hotspot Detection

A composite risk index is computed:
`Building_Poverty_Index = Building_Count × Poverty_Incidence`

## Key Analysis Results
The system produces:

- Barangay-level building distribution
- District-level population and poverty comparison
- Ranked hotspot barangays (high density + high poverty)

## OOP Design Principles Used

This project applies object-oriented programming to geospatial analysis:

- Encapsulation → Spatial logic inside classes
- Abstraction → SpatialObject hides geometry complexity
- Modularity → Separate classes for features and collections
- Reusability → AnalysisEngine reusable across datasets