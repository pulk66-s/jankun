import Routes.user_routes as user_routes

def init_routes(app):
    base_url = "/api"
    app.register_blueprint(user_routes.BP, url_prefix=f"{base_url}/users")
