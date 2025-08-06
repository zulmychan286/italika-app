# crud_firebase.py

from firebase_config import db
from firebase_admin import firestore  # Para usar firestore.SERVER_TIMESTAMP

# Guardar una nueva moto en la colección "motos"
def guardar_moto(data):
    data["fecha_hora"] = firestore.SERVER_TIMESTAMP  # Añade timestamp de servidor
    return db.collection("motos").add(data)  # Retorna referencia del documento creado

# Leer todas las motos ordenadas por fecha de creación descendente
def leer_motos():
    docs = db.collection("motos").order_by("fecha_hora", direction=firestore.Query.DESCENDING).stream()
    return [doc.to_dict() | {"id": doc.id} for doc in docs]

# Actualizar una moto por su ID
def actualizar_moto(doc_id, nuevos_datos):
    db.collection("motos").document(doc_id).update(nuevos_datos)

# Eliminar una moto por su ID
def eliminar_moto(doc_id):
    db.collection("motos").document(doc_id).delete()





