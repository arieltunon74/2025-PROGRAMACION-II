from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "dev-secret"  # Necesario para usar flash sessions

# "BD" temporal en memoria
USUARIOS = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/formulario")
def formulario():
    return render_template("formulario.html")

@app.route("/procesar", methods=["POST"])
def procesar():
    # Obtenemos los nuevos campos desde el formulario
    nombre = request.form.get("nombre", "").strip()
    apellido = request.form.get("apellido", "").strip()
    calle = request.form.get("calle", "").strip()

    # Validación: todos los campos son obligatorios
    if not nombre or not apellido or not calle:
        flash(("error", "Por favor, completá todos los campos (Nombre, Apellido y Calle)."))
        return redirect(url_for("formulario"))

    # Guardamos el nuevo registro
    USUARIOS.append({
        "nombre": nombre,
        "apellido": apellido,
        "calle": calle
    })
    
    flash(("success", f"Se registró a {nombre} {apellido} correctamente."))
    return redirect(url_for("lista"))

@app.route("/lista")
def lista():
    return render_template("lista.html", usuarios=USUARIOS)

@app.route("/acerca_de")
def acerca():
    return render_template("acerca_de.html")

if __name__ == "__main__":
    
    app.run(debug=True)