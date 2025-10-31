from flask import Blueprint
from controllers.Menu_Controller import (
    get_all_menu,
    get_menu_by_id,
    add_menu,
    update_menu,
    delete_menu
)

web = Blueprint("web", __name__)

@web.route('/')
def home():
    return "Aplikasi Flask berjalan di root!"

# Endpoint CRUD
web.route("/menu", methods=["GET"])(get_all_menu)
web.route("/menu/<int:id_menu>", methods=["GET"])(get_menu_by_id)
web.route("/menu", methods=["POST"])(add_menu)
web.route("/menu/<int:id_menu>", methods=["PUT"])(update_menu)
web.route("/menu/<int:id_menu>", methods=["DELETE"])(delete_menu)
