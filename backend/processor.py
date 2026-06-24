import pdfplumber
import re
import os

def extraer_datos_certificado(ruta_pdf):
    texto = ""
    with pdfplumber.open(ruta_pdf) as pdf:
        for pagina in pdf.pages:
            texto += pagina.extract_text() + "\n"

    # --- LÓGICA DE EXTRACCIÓN CON PATRONES (RE) ---
    
    # 1. Extraer Nombre (lo que está entre 'Otorga a:' y 'con Clave Única')
    nombre_match = re.search(r"Otorga\s+a:\s*(.*?)\s*con\s+Clave", texto, re.DOTALL | re.IGNORECASE)
    nombre = nombre_match.group(1).strip() if nombre_match else "No encontrado"

    # 2. Extraer CURP (Busca el patrón de 18 caracteres de una CURP)
    curp_match = re.search(r"([A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z\d]\d)", texto)
    curp = curp_match.group(1) if curp_match else "No encontrada"

    # 3. Extraer Folio (Busca lo que empieza con D- seguido de números)
    folio_match = re.search(r"Folio\s+CONOCER:\s*(\S+)", texto, re.IGNORECASE)
    folio = folio_match.group(1) if folio_match else "No encontrado"

    # 4. Extraer el Estándar (Curso)
    # Buscamos el texto después de 'Estándar de Competencia'
    curso_match = re.search(r"Estándar de\s+Competencia\s*(.*?)\s*Inscrito en el", texto, re.DOTALL | re.IGNORECASE)
    curso = curso_match.group(1).replace("\n", " ").strip() if curso_match else "No encontrado"

    return {
        "Nombre": nombre,
        "CURP": curp,
        "Curso": curso,
        "Folio": folio
    }

# --- PRUEBA DEL MOTOR ---
# Si tienes el PDF en la carpeta uploads, puedes probarlo así:
# print(extraer_datos_certificado("backend/uploads/ejemplo.pdf"))