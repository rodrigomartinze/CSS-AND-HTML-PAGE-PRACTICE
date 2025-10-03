from flask import Flask, render_template, request

app = Flask(__name__)  # Corregido aquí

@app.route("/", methods=["GET", "POST"])
def formulario():
    if request.method == "POST":
        id= request.form.get("ID")
        nombre = request.form.get("nombre")
        direccion = request.form.get("direccion")
        telefono= request. form. get("telefono")
        email = request.form.get("email")
        sexo= request.form.get("sexo")
        mensaje = request.form.get("mensaje")
        # Aquí puedes procesar los datos o guardarlos
        return f"<h2>Gracias, {nombre}! Hemos recibido tu mensaje.</h2>"
    return render_template("formulario.html")

if __name__ == "__main__": 
    app.run(debug=True)