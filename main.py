from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import json
import zipfile
import tempfile
import os
import geopandas as gpd

app = FastAPI(title="AgriMap Mock API", version="0.1")

# Libera acesso do frontend (Vercel, localhost, etc.)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "API mock do AgriMap está rodando!"}

@app.get("/ndvi")
def get_ndvi():
    with open("data/ndvi_mock.json") as f:
        return json.load(f)

@app.get("/weather")
def get_weather():
    with open("data/weather_mock.json") as f:
        return json.load(f)

@app.get("/alerts")
def get_alerts():
    with open("data/alerts_mock.json") as f:
        return json.load(f)

@app.get("/yield")
def get_yield():
    with open("data/yield_mock.json") as f:
        return json.load(f)

@app.post("/upload_shapefile")
async def upload_shapefile(file: UploadFile = File(...)):
    """
    Endpoint para fazer upload de shapefile (.zip) e converter para GeoJSON
    """
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            # Salva o arquivo ZIP
            zip_path = os.path.join(tmpdir, file.filename)
            with open(zip_path, "wb") as f:
                f.write(await file.read())
            
            # Extrai o ZIP
            with zipfile.ZipFile(zip_path, "r") as zip_ref:
                file_list = zip_ref.namelist()
                print(f"📦 Arquivos no ZIP: {file_list}")
                zip_ref.extractall(tmpdir)
            
            # Procura recursivamente por arquivos .shp (incluindo subpastas)
            shp_files = []
            for root, dirs, files in os.walk(tmpdir):
                for filename in files:
                    if filename.endswith(".shp"):
                        shp_files.append(os.path.join(root, filename))
            
            print(f"🔍 Arquivos .shp encontrados: {shp_files}")
            
            if not shp_files:
                # Lista todos os arquivos para debug
                all_files = []
                for root, dirs, files in os.walk(tmpdir):
                    all_files.extend(files)
                extensions = list(set([os.path.splitext(f)[1] for f in all_files]))
                raise HTTPException(
                    status_code=400, 
                    detail=f"Nenhum arquivo .shp encontrado. Extensões encontradas: {extensions}"
                )
            
            shp_path = shp_files[0]
            print(f"📍 Processando: {shp_path}")
            
            # Lê o shapefile
            gdf = gpd.read_file(shp_path)
            print(f"✅ Shapefile lido: {len(gdf)} features")
            
            # Corrige geometrias inválidas automaticamente
            invalid_count = (~gdf.is_valid).sum()
            if invalid_count > 0:
                print(f"⚠️ Corrigindo {invalid_count} geometrias inválidas...")
                gdf['geometry'] = gdf.buffer(0)
            
            # Remove geometrias nulas
            null_count = gdf.geometry.isnull().sum()
            if null_count > 0:
                print(f"⚠️ Removendo {null_count} geometrias nulas...")
                gdf = gdf[gdf.geometry.notnull()]
            
            # Converte para GeoJSON
            geojson = json.loads(gdf.to_json())
            print(f"🎉 Conversão concluída: {len(geojson.get('features', []))} features no GeoJSON")
            
            return geojson
            
    except zipfile.BadZipFile:
        raise HTTPException(status_code=400, detail="Arquivo ZIP inválido")
    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Erro detalhado: {type(e).__name__}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao processar shapefile: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
