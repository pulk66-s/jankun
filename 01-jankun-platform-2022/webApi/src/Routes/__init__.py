import Routes.user_routes as user_routes
import Routes.build_routes as build_routes
import Routes.job_routes as job_routes
import Routes.test_routes as test_routes

def init_routes(app):
    base_url = "/api"
    app.register_blueprint(user_routes.BP, url_prefix=f"{base_url}/users")
    app.register_blueprint(build_routes.BP, url_prefix=f"{base_url}/builds")
    app.register_blueprint(job_routes.BP, url_prefix=f"{base_url}/jobs")
    app.register_blueprint(test_routes.BP, url_prefix=f"{base_url}/tests")
