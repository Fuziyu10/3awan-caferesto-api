from flask import Blueprint
from controllers.Menu_Controller import (
    get_all_menu,
    get_menu_by_id,
    add_menu,
    update_menu,
    delete_menu
)

# Definisikan blueprint dulu
web = Blueprint("web", __name__)

# Route untuk homepage / tes API
#@web.route('/api')
#def index():
    #return "API menu - Flask berjalan!"

# Endpoint API CRUD menu
web.route("/menu", methods=["GET"])(get_all_menu)           # GET semua menu
web.route("/menu/<int:id_menu>", methods=["GET"])(get_menu_by_id)  # GET berdasarkan ID
web.route("/menu", methods=["POST"])(add_menu)              # Tambah menu
web.route("/menu/<int:id_menu>", methods=["PUT"])(update_menu)     # Update menu
web.route("/menu/<int:id_menu>", methods=["DELETE"])(delete_menu)  # Hapus buku
