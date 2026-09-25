from dataclasses import dataclass


@dataclass(frozen=True)
class GridCell:
    id: str
    min_lon: float
    min_lat: float
    max_lon: float
    max_lat: float


def make_grid(bbox: list[float], cell_size_deg: float = 0.01) -> list[GridCell]:
    """Create a deterministic rectangular research grid for an AOI."""
    min_lon, min_lat, max_lon, max_lat = bbox
    if cell_size_deg <= 0:
        raise ValueError("cell_size_deg must be positive")
    cells: list[GridCell] = []
    row = 0
    lat = min_lat
    while lat < max_lat:
        col = 0
        lon = min_lon
        while lon < max_lon:
            hi_lon = min(lon + cell_size_deg, max_lon)
            hi_lat = min(lat + cell_size_deg, max_lat)
            cells.append(GridCell(f"r{row:04d}c{col:04d}", lon, lat, hi_lon, hi_lat))
            lon = hi_lon
            col += 1
        lat = hi_lat
        row += 1
    return cells
