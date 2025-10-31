from flask import jsonify, request
from config.database import SessionLocal
from models.Menu_Model import Menu
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

# --- GET: Semua menu ---
def get_all_menu():
    db: Session = SessionLocal()
    try:
        data = db.query(Menu).all()

        return jsonify([
            {
                "id_menu": m.id_menu,
                "name": m.name,
                "price": m.price,
                "category": m.category,
                "image_url": m.image_url
            } for m in data
        ])
    finally:
        db.close()


# --- GET: Menu berdasarkan ID ---
def get_menu_by_id(id_menu):
    db: Session = SessionLocal()
    try:
        menu = db.query(Menu).filter(Menu.id_menu == id_menu).first()

        if not menu:
            return jsonify({"message": "Menu tidak ditemukan"}), 404

        return jsonify({
            "id_menu": menu.id_menu,
            "name": menu.name,
            "price": menu.price,
            "category": menu.category,
            "image_url": menu.image_url
        })
    finally:
        db.close()


# --- POST: Tambah menu baru ---
def add_menu():
    if not request.is_json:
        return jsonify({"message": "Gunakan format JSON"}), 400

    body = request.json
    required_fields = ["name", "price", "category", "image_url"]

    if not all(field in body and body[field] for field in required_fields):
        return jsonify({"message": "Data tidak lengkap"}), 400

    db: Session = SessionLocal()
    try:
        # Cek duplikasi nama menu
        if db.query(Menu).filter(Menu.name.ilike(body["name"])).first():
            return jsonify({"message": "Nama menu sudah terdaftar"}), 400

        # Buat objek baru
        new_menu = Menu(
            name=body["name"],
            price=body["price"],
            category=body["category"],
            image_url=body["image_url"]
        )
        db.add(new_menu)
        db.commit()
        db.refresh(new_menu)

        return jsonify({
            "message": "Menu berhasil ditambahkan",
            "id_menu": new_menu.id_menu,
        }), 201

    except IntegrityError as e:
        db.rollback()
        import traceback
        print("=== ERROR DETAIL ===")
        traceback.print_exc()
        return jsonify({
            "message": "Terjadi kesalahan database",
            "error": str(e.orig)
        }), 500
    finally:
        db.close()


# --- PUT: Update menu ---
def update_menu(id_menu):
    if not request.is_json:
        return jsonify({"message": "Gunakan format JSON"}), 400

    body = request.json
    db: Session = SessionLocal()
    try:
        menu = db.query(Menu).filter(Menu.id_menu == id_menu).first()

        if not menu:
            return jsonify({"message": "Menu tidak ditemukan"}), 404

        # Cek duplikasi nama (kalau diubah)
        if "name" in body and body["name"].lower() != menu.name.lower():
            if db.query(Menu).filter(Menu.name.ilike(body["name"])).first():
                return jsonify({"message": "Nama menu sudah terdaftar"}), 400

        # Update data menu
        menu.name = body.get("name", menu.name)
        menu.price = body.get("price", menu.price)
        menu.category = body.get("category", menu.category)
        menu.image_url = body.get("image_url", menu.image_url)

        db.commit()
        db.refresh(menu)

        return jsonify({
            "message": "Menu berhasil diperbarui",
            "id_menu": menu.id_menu
        })
    except IntegrityError as e:
        db.rollback()
        return jsonify({
            "message": "Terjadi kesalahan database",
            "error": str(e.orig)
        }), 500
    finally:
        db.close()


# --- DELETE: Hapus menu ---
def delete_menu(id_menu):
    db: Session = SessionLocal()
    try:
        menu = db.query(Menu).filter(Menu.id_menu == id_menu).first()

        if not menu:
            return jsonify({"message": "Menu tidak ditemukan"}), 404

        db.delete(menu)
        db.commit()

        return jsonify({"message": "Menu berhasil dihapus"})
    finally:
        db.close()
