import ezdxf
import matplotlib.pyplot as plt
import math
from shapely import *
from ezdxf.path import make_path
from collections import Counter
from shapely.ops import polygonize, unary_union
from shapely.geometry import Polygon, Point, linestring



def get_dxf_bounds(file_path, tolerance=0.01):
    """Compute the bounding box (width, height) of a DXF file."""

    polygons, lines = load_dxf_geometry(file_path, tolerance)

    # Combine all extracted geometries
    geometries = polygons + lines

    # Handle empty geometry
    if not geometries:
        return None, None

    # Calculate global bounding box
    min_x = min(g.bounds[0] for g in geometries)
    min_y = min(g.bounds[1] for g in geometries)
    max_x = max(g.bounds[2] for g in geometries)
    max_y = max(g.bounds[3] for g in geometries)

    # Calculate dimensions
    width = max_x - min_x
    height = max_y - min_y

    return width, height



def get_cutting_length(file_path):
    polygons, lines = load_dxf_geometry(file_path, 1e-3)
    polygon_length = sum(p.length for p in polygons)
    line_length = sum(l.length for l in lines)

    return polygon_length + line_length



def get_number_of_holes(
    file_path,
    area_tolerance=1e-3,
    tolerance=0.01,
    grid_size=1e-6
):
    """Count internal cutouts in a DXF file."""

    polygons, lines = load_dxf_geometry(file_path, tolerance)

    # Reconstruct closed contours using a precision grid
    if lines:
        merged_lines = union_all(lines, grid_size=grid_size)
        reconstructed = list(polygonize(merged_lines))
    else:
        reconstructed = []

    # Collect all contour boundaries as independent polygons
    contours = []

    for poly in polygons + reconstructed:
        contours.append(Polygon(poly.exterior))

        for interior in poly.interiors:
            contours.append(Polygon(interior))

    # Remove invalid, degenerate and duplicate contours
    unique_contours = []

    for poly in contours:
        if not poly.is_valid or poly.area <= area_tolerance:
            continue

        if not any(poly.equals(other) for other in unique_contours):
            unique_contours.append(poly)

    # Identify holes based on nesting depth
    hole_count = 0

    for poly in unique_contours:
        depth = sum(
            other.contains(poly)
            for other in unique_contours
            if other is not poly and other.area > poly.area
        )

        if depth % 2 == 1:
            hole_count += 1

    return hole_count


def load_dxf_geometry(file_path, tolerance=0.01):
    """Extract 2D geometry from DXF into Shapely objects."""

    doc = ezdxf.readfile(file_path)
    msp = doc.modelspace()

    polygons = []
    lines = []
    unsupported = Counter()

    supported_types = {
        "LINE",
        "LWPOLYLINE",
        "POLYLINE",
        "CIRCLE",
        "ARC",
        "ELLIPSE",
        "SPLINE",
        "POINT"
    }

    for e in msp:
        etype = e.dxftype()

        if etype not in supported_types:
            unsupported[etype] += 1
            continue

        try:
            # Exclude polygon meshes and polyface meshes
            if etype == "POLYLINE":
                if not (e.is_2d_polyline or e.is_3d_polyline):
                    print("Warning: Unsupported polyline type")
                    continue

            # Handle POINT entities separately
            if etype == "POINT":
                location = e.dxf.location
                lines.append(Point(location.x, location.y))
                continue

            # Convert DXF entity into a path
            path = make_path(e)

            # Approximate curved geometry
            points = [
                (v.x, v.y)
                for v in path.flattening(distance=tolerance)
            ]

            if len(set(points)) < 2:
                print(f"Warning: Degenerate {etype}")
                continue

            # Closed geometry
            if path.is_closed:

                if len(set(points)) < 3:
                    print(f"Warning: Insufficient vertices in {etype}")
                    continue

                polygon = Polygon(points)

                if polygon.is_valid and polygon.area > 0:
                    polygons.append(polygon)
                else:
                    print(f"Warning: Invalid polygon from {etype}")

            # Open geometry
            else:
                line = LineString(points)

                if line.length > 0:
                    lines.append(line)

        except Exception as exc:
            print(f"Error processing {etype}: {exc}")

    # Report unsupported entities
    if unsupported:
        print("Unsupported DXF entities:", dict(unsupported))

    return polygons, lines

def plot_dxf(file_path):
    """Plot the geometry using matplotlib."""
    polygons, lines = load_dxf_geometry(file_path)

    plt.figure(figsize=(8, 8))
    ax = plt.gca()
    ax.set_aspect("equal", "box")

    # Plot polygons
    for poly in polygons:
        x, y = poly.exterior.xy
        plt.plot(x, y, color="black", linewidth=0.8)

    # Plot lines
# Plot lines and points
    for line in lines:
        if line.geom_type == "Point":
            plt.plot(line.x, line.y, "ro", markersize=3)
        else:
            x, y = line.xy
            plt.plot(x, y, color="black", linewidth=0.8)

    plt.title(f"DXF Shape: {file_path}")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.show()

# new features: number of vertices

def get_number_of_vertices(path):
    doc = ezdxf.readfile(path)
    msp = doc.modelspace()

    vertices = set()

    for e in msp:
        etype = e.dxftype()
        pts = []

        if etype == "LINE":
            pts = [e.dxf.start, e.dxf.end]

        elif etype == "LWPOLYLINE":
            pts = e.get_points("xy")

        elif etype == "POLYLINE":
            pts = [v.dxf.location for v in e.vertices]

        elif etype == "ARC":
            pts = [e.start_point, e.end_point]

        for p in pts:
            point = (round(p[0], 6), round(p[1], 6))
            vertices.add(point)

    return len(vertices)

print(get_number_of_holes("/Users/santiagotawata/Desktop/KIT_WS 26:27/Data_science_for_engineerings/Challange_1_LaserCut-GmbH/DSF4E_Challenge1-2/10991360/Geo (14).DXF"))