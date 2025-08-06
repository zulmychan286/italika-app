from fpdf import FPDF
from datetime import datetime
import os
import re

class PDF(FPDF):
    def header(self):
        # Línea superior con nombre del centro
        self.set_font('Arial', 'B', 14)
        self.set_text_color(0, 0, 0)
        self.cell(0, 10, 'Centro de Servicio Itálika "El Pedal Dorado"', 0, 1, 'C')

        # Dirección y contacto
        self.set_font('Arial', '', 10)
        self.cell(0, 6, 'Calle Principal #123, Col. Centro, Izamal, Yucatán, C.P. 97540', 0, 1, 'C')
        self.cell(0, 6, 'Teléfono: 988 954 1267 | Correo: contacto@pedaldorado.com.mx', 0, 1, 'C')
        self.cell(0, 6, 'RFC: PED123456T78', 0, 1, 'C')
        # Aquí reemplacé los guiones largos por guiones normales
        self.cell(0, 6, 'Horario: Lunes a Viernes 8:00 am - 6:00 pm | Sábado 9:00 am - 2:00 pm', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')


def crear_pdf_desde_formulario(datos, imagenes_entrada_paths, imagenes_salida_paths):
    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # Datos del cliente
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Datos del Cliente:", ln=True, align='L')
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 8, f"Nombre: {datos.get('nombre', '')}", ln=True)
    pdf.cell(0, 8, f"Teléfono: {datos.get('telefono', '')}", ln=True)
    pdf.cell(0, 8, f"Modelo: {datos.get('modelo', '')}", ln=True)
    pdf.cell(0, 8, f"Número de Serie: {datos.get('numero_serie', '')}", ln=True)
    pdf.cell(0, 8, f"Fecha: {datos.get('fecha', '')}", ln=True)
    pdf.cell(0, 8, f"Hora: {datos.get('hora', '')}", ln=True)
    pdf.multi_cell(0, 8, f"Observaciones: {datos.get('observaciones', '')}")

    # Fotos de entrada
    if imagenes_entrada_paths:
        pdf.ln(8)
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, "Fotos de Entrada:", ln=True)
        for img_path in imagenes_entrada_paths:
            if os.path.exists(img_path):
                pdf.image(img_path, w=90)
                pdf.ln(5)

    # Fotos de salida
    if imagenes_salida_paths:
        pdf.ln(8)
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, "Fotos de Salida:", ln=True)
        for img_path in imagenes_salida_paths:
            if os.path.exists(img_path):
                pdf.image(img_path, w=90)
                pdf.ln(5)

    # Fecha y hora de generación
    pdf.ln(10)
    pdf.set_font('Arial', 'I', 10)
    pdf.cell(0, 10, f"Reporte generado: {datos.get('fecha_hora_actual', '')}", ln=True, align='R')

    # Nombre del archivo
    nombre_raw = datos.get('nombre', 'reporte')
    nombre_limpio = re.sub(r'[^a-zA-Z0-9]', '', nombre_raw).lower()

    fecha_raw = datos.get('fecha', '')
    hora_raw = datos.get('hora', '').replace(':', '')

    if fecha_raw and hora_raw:
        filename = f"{nombre_limpio}_{fecha_raw}_{hora_raw}.pdf"
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{nombre_limpio}_{timestamp}.pdf"

    folder = "reportes_pdf"
    os.makedirs(folder, exist_ok=True)
    filepath = os.path.join(folder, filename)

    pdf.output(filepath)
    return filepath























































