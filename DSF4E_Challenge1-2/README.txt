# Changes to DXF Geometry Analysis

## General Problem and Solution

Previously, the individual analysis functions loaded and interpreted DXF files independently. Since each function only loaded some different DXF entity types, some geometries were missing from the functions calculations, leading to inaccurate results for some geometries.

Now, all functions use `load_dxf_geometry()` as the geometry extraction method. This ensures consistent entity handling, and reduces the amount of code for each function.

## Changes to Individual Functions

### `load_dxf_geometry()`
- Extended support to eight entity types: `LINE`, `LWPOLYLINE`, `POLYLINE`, `CIRCLE`, `ARC`, `ELLIPSE`, `SPLINE` and `POINT`.
- Introduced `make_path()` for geometry conversion.
- Added curve approximation with configurable tolerance.
- Added geometry validation and reporting of unsupported entities.

### `get_cutting_length()`
- Previously calculated cutting lengths separately for individual entity types, ignoring some curved geometries.
- Now calculates the total cutting length using the Shapely geometries provided by `load_dxf_geometry()`.

### `get_number_of_holess()`
- Previously counted all circles as holes and could not recognize contours consisting of individual lines.
- Now reconstructs closed contours using a precision grid.
- Removes invalid, degenerate and duplicate contours.
- Identifies holes based on contour containment and nesting depth.

### `get_dxf_bounds()`
- Previously ignored certain entity types and calculated incorrect bounding boxes for partial circular arcs.
- Now calculates the global bounding box using all extracted Shapely geometries.

### `plot_dxf()`
- Now plots all entities including ARC (rounded corners)
- Added visualization of `POINT` entities as red dots.

## Result

The updated implementation provides more consistent geometry analysis, improved accuracy, broader DXF entity support and better maintainability through centralized geometry extraction.