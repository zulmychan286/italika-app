from flask import Flask, render_template, request, send_file, send_from_directory, jsonify, redirect, url_for
import os
from datetime import datetime
from utils.generar_pdf import crear_pdf_desde_formulario

app = Flask(__name__)

# === Configuración de carpetas ===
UPLOAD_FOLDER = os.path.join('static', 'imagenes')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

REPORTES_FOLDER = os.path.join('reportes_pdf')
os.makedirs(REPORTES_FOLDER, exist_ok=True)

# === Rutas principales ===

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/panel')
def panel():
    hora_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render_template('index.html', hora=hora_actual)

@app.route('/menu')
def menu():
    return render_template('menu.html')

@app.route('/historial')
def historial():
    try:
        archivos = [f for f in os.listdir(REPORTES_FOLDER) if f.endswith('.pdf')]
        return render_template('historial.html', archivos=archivos)
    except Exception as e:
        return f"Error al cargar historial: {e}", 500

@app.route('/generar_pdf', methods=['POST'])
def generar_pdf_route():
    datos = {
        'nombre': request.form.get('nombre'),
        'telefono': request.form.get('telefono'),
        'modelo': request.form.get('modelo'),
        'numero_serie': request.form.get('numero_serie'),
        'fecha': request.form.get('fecha'),
        'hora': request.form.get('hora'),
        'observaciones': request.form.get('observaciones'),
        'fecha_hora_actual': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    print("Archivos de entrada recibidos:", [img.filename for img in request.files.getlist('foto_entrada[]')])
    print("Archivos de salida recibidos:", [img.filename for img in request.files.getlist('foto_salida[]')])

    imagenes_entrada_paths = guardar_imagenes(request.files.getlist('foto_entrada[]'), 'entrada')
    imagenes_salida_paths = guardar_imagenes(request.files.getlist('foto_salida[]'), 'salida')

    try:
        pdf_path = crear_pdf_desde_formulario(datos, imagenes_entrada_paths, imagenes_salida_paths)

        # Guardar en reportes_pdf automáticamente
        nombre_archivo = os.path.basename(pdf_path)
        destino = os.path.join(REPORTES_FOLDER, nombre_archivo)
        os.rename(pdf_path, destino)

        return send_file(destino, as_attachment=True, download_name=nombre_archivo)
    except FileNotFoundError as e:
        return f"Error: {e}", 500
    except Exception as e:
        return f"Error inesperado: {e}", 500

# === Función para guardar imágenes ===

def guardar_imagenes(lista_imagenes, tipo):
    rutas = []
    for imagen in lista_imagenes:
        if imagen and imagen.filename != '':
            timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
            filename = f"{timestamp}_{tipo}_{imagen.filename}"
            path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            imagen.save(path)
            rutas.append(path)
    return rutas

# === Rutas para historial ===

@app.route('/ver/<nombre>')
def ver_archivo(nombre):
    return send_from_directory(REPORTES_FOLDER, nombre)

@app.route('/descargar/<nombre>')
def descargar_archivo(nombre):
    return send_from_directory(REPORTES_FOLDER, nombre, as_attachment=True)

@app.route('/eliminar/<nombre>', methods=['POST'])
def eliminar_archivo(nombre):
    
    try:
        os.remove(os.path.join(REPORTES_FOLDER, nombre))
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
    
@app.route('/logout')
def logout():
    return redirect(url_for('index'))
@app.route('/logout_panel')
def logout_panel():
    return redirect(url_for('index'))

# === Iniciar servidor ===

if __name__ == '__main__':
    app.run(debug=True, port=5000)




