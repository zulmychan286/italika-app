import qrcode
from PIL import Image

def generar_codigo_qr(url, nombre_archivo='qrcode.png'):
    qr = qrcode.QRCode(
        version=1,  # tamaño del QR (1-40)
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,  # tamaño de cada cuadro del QR
        border=4,     # ancho del borde (mínimo 4)
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(nombre_archivo)
    print(f"Código QR generado y guardado como '{nombre_archivo}'.")

    # Opcional: mostrar el QR en pantalla (requiere PIL)
    img.show()

if __name__ == "__main__":
    url = input("Ingresa la URL para generar el código QR: ")
    generar_codigo_qr(url)
