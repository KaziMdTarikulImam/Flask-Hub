from flask import Blueprint, render_template
from flask.views import MethodView


test_routes = Blueprint('test_routes', __name__)

################################## Login Route ##################################
class Test(MethodView):
    def get(self):
        return render_template("index.html")
    
    def post(self):
        pass

test_routes.add_url_rule('/', view_func=Test.as_view("index"), methods=['GET', 'POST'])