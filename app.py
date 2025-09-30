from flask import Flask, render_template
from flask_restful import Resource, Api
# Como vamos a leer un archivo json, importamos el paquete correspondiente:
import json

app = Flask(__name__)

# Creamos la API a partir de la app
api = Api(app)

@app.route("/")
def home():
    return render_template("index.html")
archivo = "reservas_naturales.json"

class ReservasProvincia(Resource):
    def get(self, provincia):
        try:
            with open(archivo, "r") as datos:
                datos = json.load(datos)
        except:
            return "Error al acceder al archivo de datos", 500        
        
        datos_provincia = datos.get(provincia, "error")     
        if datos_provincia == "error":
            return f"Error: {provincia} no es una jurisdiccion de Argentina.", 404
        return datos_provincia
    
class ReservasTotal(Resource):
    def get(self):
        try:
            with open(archivo, "r") as datos:
                datos = json.load(datos)
        except:
            return "Error al acceder al archivo de datos", 500        
        respuesta = {}
        
        for key, value in datos.items():
            respuesta[key] = {
              "Provincia": value['jurisdiccion'],
              "Total_cantidad": value['total_cantidad'],
              "Total_ha": value["total_ha"]  
            }    
        return respuesta     

api.add_resource(ReservasProvincia, "/reservas/<string:provincia>")           
api.add_resource(ReservasTotal,"/reservas/")        

if __name__ == "__main__":
    app.run(debug=True)
    