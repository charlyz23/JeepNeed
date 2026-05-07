import json
from database import get_all_routes


def find_route(origin, destination, jeep=None):
    routes = get_all_routes()

    for j, stops_json, polyline_json in routes:
        if jeep and j != jeep:
            continue
        stops = json.loads(stops_json)
        polyline = json.loads(polyline_json)

        names = [s["name"] for s in stops]

        if origin in names and destination in names:
            o = names.index(origin)
            d = names.index(destination)

            # forward
            if o < d:
                return j, stops[o:d+1], polyline

            # reverse
            else:
                return j, list(reversed(stops[d:o+1])), list(reversed(polyline))

    return None


def find_all_routes(origin, destination):
    routes = get_all_routes()
    results = []

    for j, stops_json, polyline_json, color in routes:
        stops = json.loads(stops_json)
        polyline = json.loads(polyline_json)

        names = [s["name"] for s in stops]

        if origin in names and destination in names:
            o = names.index(origin)
            d = names.index(destination)

            # forward
            if o < d:
                results.append((j, stops[o:d+1], polyline, color))

            # reverse
            else:
                results.append((j, list(reversed(stops[d:o+1])), list(reversed(polyline)), color))

    return results