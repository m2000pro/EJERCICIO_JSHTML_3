from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("login.html", mensaje="")

@app.route("/login", methods=["POST"])
def login():
    usuario = request.form.get("usuario")
    clave = request.form.get("clave")

    users=["IVAN","ANDRES","LARISSA","ALBERTO","GRACIELA","ADALBERTO"]
    pw=[23,67,34,21,76,54]
    i=0
    while i < len(users):
        if usuario ==users[i]  and clave == str(pw[i]):
            return render_template("ejercicio3.html", mensaje="")
        i=i+1

    return render_template("login.html", mensaje="Usuario o contraseña incorrectos. Pruebe: " \
            "          IVAN - 23")

@app.route("/ejerc3")
def logout():
    return render_template("login.html", mensaje="")

if __name__ == "__main__":
    app.run(debug=True)
