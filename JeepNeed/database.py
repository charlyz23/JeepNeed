import sqlite3
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "routes.db")


def get_connection():
    return sqlite3.connect(DB_FILE)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS routes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        jeep TEXT NOT NULL,
        stops TEXT NOT NULL,
        polyline TEXT NOT NULL,
        color TEXT NOT NULL
    )
    """)

    # Add color column if it doesn't exist (for existing databases)
    try:
        cursor.execute("ALTER TABLE routes ADD COLUMN color TEXT NOT NULL DEFAULT '#FFD700'")
    except sqlite3.OperationalError:
        pass  # Column already exists

    conn.commit()
    conn.close()


def seed_routes(routes):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT jeep FROM routes")
    existing_routes = {row[0] for row in cursor.fetchall()}
    route_names = {route["jeep"] for route in routes}

    # Remove older routes that are no longer defined in current route data
    for existing in existing_routes - route_names:
        cursor.execute("DELETE FROM routes WHERE jeep = ?", (existing,))

    # Insert any new routes not currently in the DB
    for route in routes:
        if route["jeep"] not in existing_routes:
            cursor.execute(
                "INSERT INTO routes (jeep, stops, polyline, color) VALUES (?, ?, ?, ?)",
                (
                    route["jeep"],
                    json.dumps(route["stops"]),
                    json.dumps(route["polyline"]),
                    route.get("color", "#FFD700")
                ),
            )
        else:
            # Update color if different
            cursor.execute("SELECT color FROM routes WHERE jeep = ?", (route["jeep"],))
            current_color = cursor.fetchone()[0]
            new_color = route.get("color", "#FFD700")
            if current_color != new_color:
                cursor.execute("UPDATE routes SET color = ? WHERE jeep = ?", (new_color, route["jeep"]))
    conn.commit()
    conn.close()


def get_all_routes():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT jeep, stops, polyline, color FROM routes")
    rows = cursor.fetchall()
    conn.close()

    return rows