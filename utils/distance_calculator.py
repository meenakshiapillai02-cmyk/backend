from math import radians, sin, cos, asin, sqrt


def distance_meters(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculate approximate straight-line distance using the Haversine formula."""
    earth_radius_m = 6_371_000
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    return 2 * earth_radius_m * asin(sqrt(a))
