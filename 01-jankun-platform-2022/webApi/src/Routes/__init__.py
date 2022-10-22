import Routes.user_routes as user_routes
import Routes.build_routes as build_routes

def init_routes(app):
    base_url = "/api"
    app.register_blueprint(user_routes.BP, url_prefix=f"{base_url}/users")
    app.register_blueprint(build_routes.BP, url_prefix=f"{base_url}/builds")