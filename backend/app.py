from flask import Flask, render_template, request, send_file
import os
from processor import extraer_datos_certificado
from excel_filler import llenar_excel

app = Flask(__name__, template_folder='../frontend', static_folder='../frontend')

UPLOAD_FOLDER = 'backend/uploads'
OUTPUT_FOLDER = 'backend/outputs'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    # 1. Recibir la plantilla de Excel
    file_plantilla = request.files['plantilla']
    ruta_plantilla = os.path.join(UPLOAD_FOLDER, "plantilla_temp.xlsx")
    file_plantilla.save(ruta_plantilla)

    # 2. Recibir los PDFs
    archivos_pdf = request.files.getlist('pdfs')
    datos_extraidos = []

    for f in archivos_pdf:
        if f.filename.endswith('.pdf'):
            ruta_pdf = os.path.join(UPLOAD_FOLDER, f.filename)
            f.save(ruta_pdf)
            
            # Extraer la info usando el motor de processor.py
            info = extraer_datos_certificado(ruta_pdf)
            datos_extraidos.append(info)

    # 3. Llenar el Excel que el usuario subió
    if datos_extraidos:
        nombre_resultado = "Reporte_Final.xlsx"
        ruta_final = llenar_excel(datos_extraidos, ruta_plantilla, nombre_resultado)
        
        return send_file(os.path.abspath(ruta_final), as_attachment=True)

    return "Error: No se pudieron procesar los archivos."

if __name__ == '__main__':
    for folder in [UPLOAD_FOLDER, OUTPUT_FOLDER]:
        if not os.path.exists(folder): os.makedirs(folder)
    app.run(debug=True)