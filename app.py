
from flask import Flask, render_template, request

app = Flask(__name__)


# MENU PRINCIPAL
@app.route("/")
def inicio():
    return render_template("index.html")


# EJERCICIO 1: CALCULO DE COMPRAS
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():

    nombre = ""
    total = 0
    descuento = 0
    total_pagar = 0

    if request.method == "POST":

        nombre = request.form["nombre"]
        edad = int(request.form["edad"])
        cantidad = int(request.form["cantidad"])

        precio = cantidad * 9000

        if edad >= 18 and edad <= 30:
            descuento = precio * 0.15

        elif edad > 30:
            descuento = precio * 0.25

        else:
            descuento = 0

        total = precio
        total_pagar = total - descuento

    return render_template(
        "ejercicio1.html",
        nombre=nombre,
        total=total,
        descuento=descuento,
        total_pagar=total_pagar
    )


# EJERCICIO 2: INICIO DE SESION
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():

    mensaje = ""

    if request.method == "POST":

        usuario = request.form["usuario"]
        contrasena = request.form["contrasena"]

        if usuario == "juan" and contrasena == "admin":
            mensaje = "Bienvenido Administrador juan"

        elif usuario == "pepe" and contrasena == "user":
            mensaje = "Bienvenido Usuario pepe"

        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template(
        "ejercicio2.html",
        mensaje=mensaje
    )


if __name__ == "__main__":
    app.run(debug=True)
