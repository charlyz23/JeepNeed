from database import init_db, seed_routes
from routes_data import routes
from ui import landing_page

init_db()
seed_routes(routes)

landing_page()