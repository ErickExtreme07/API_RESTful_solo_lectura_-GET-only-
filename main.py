from fastapi import FastAPI, HTTPException
import requests

app = FastAPI(title="API Vacunación Sarampión Panamá")

# URL del Banco Mundial
DATA_URL = "https://worldbank.org"


def obtener_datos_reales():
    """Obtiene datos con manejo de errores robusto."""
    try:
        # Añadimos un 'User-Agent' para que el Banco Mundial no bloquee la petición
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(DATA_URL, headers=headers, timeout=10)

        if response.status_code == 200:
            data = response.json()
            # El Banco Mundial devuelve una lista donde [1] son los datos
            if isinstance(data, list) and len(data) > 1:
                registros_crudos = data[1]
                return procesar_registros(registros_crudos)
    except Exception as e:
        print(f"⚠️ Error conectando a la API: {e}")

    # DATOS DE RESPALDO (Si falla el internet, la API sigue funcionando)
    print("✅ Usando datos de respaldo locales.")
    return [
        {"año": 2022, "region": "Nacional", "porcentaje": 85, "indicador": "Respaldo"},
        {"año": 2021, "region": "Nacional", "porcentaje": 82, "indicador": "Respaldo"}
    ]


def procesar_registros(datos):
    registros = []
    provincias = ["Panamá", "Colón", "Chiriquí", "Coclé", "Veraguas"]
    for item in datos:
        if item.get('value') is not None:
            año = int(item['date'])
            valor = item['value']
            registros.append({"año": año, "region": "Nacional", "porcentaje": valor, "indicador": "Real"})
            # Simulación regional
            for i, prov in enumerate(provincias):
                registros.append(
                    {"año": año, "region": prov, "porcentaje": round(valor - (i * 1.2), 2), "indicador": "Simulado"})
    return registros


# Carga inicial
db_vacunas = obtener_datos_reales()


@app.get("/")
def inicio():
    return {"mensaje": "API de Vacunación contra Sarampión en Panamá - Funcionando"}


@app.get("/vacunas")
def listar_todos():
    return db_vacunas


@app.get("/vacunas/{anio}")
def obtener_por_anio(anio: int):
    resultado = [r for r in db_vacunas if r["año"] == anio]
    if not resultado:
        raise HTTPException(status_code=404, detail="Año no encontrado")
    return resultado


@app.get("/vacunas/provincia/{nombre}")
def obtener_por_provincia(nombre: str):
    resultado = [r for r in db_vacunas if r["region"].lower() == nombre.lower()]
    if not resultado:
        raise HTTPException(status_code=404, detail="Provincia no encontrada")
    return resultado
