# Importamos Flask y una funcion que permite mostrar un HTML.
from flask import Flask, render_template


# Creamos la aplicacion principal.
# Este objeto sera el centro de nuestro proyecto Flask.
app = Flask(__name__)


# Cuando alguien entra a la direccion principal del sitio, Flask ejecuta
# esta funcion y devuelve la pagina `index.html`.
@app.route("/")
def inicio():

    titulo = "Panel de inicio"
    usuario = "Andrea"
    mensaje = "Bienvenida a Flask"
    # `render_template` busca archivos dentro de la carpeta `templates`.
    return render_template("index.html",
                            titulo=titulo,
    usuario=usuario,
    mensaje=mensaje)






@app.route("/contac")
def contac():
    # `render_template` busca archivos dentro de la carpeta `templates`.
    return render_template("template/contac.html")


@app.route("/hello")
def hello():
    # `render_template` busca archivos dentro de la carpeta `templates`.
    return render_template("hello.html")


@app.route("/ACERCA")
def acerca():

    return render_template("template/ACERCA.html")

@app.route("/hola")
def hola():
    # `render_template` busca archivos dentro de la carpeta `templates`.
    return render_template("hola.html")

@app.route("/recursos")
def recursos():
    recursos = [
    "Entorno virtual",
    "Rutas en Flask",
    "Plantillas HTML",
    "Variables con Jinja"
]
    return render_template("recursos.html", recursos=recursos)



# Este bloque se ejecuta solo si corremos `python app.py` desde la terminal.
if __name__ == "__main__":
    # `debug=True` sirve en desarrollo porque reinicia el servidor
    # cuando detecta cambios y muestra errores con mas detalle.
    app.run(debug=True)
