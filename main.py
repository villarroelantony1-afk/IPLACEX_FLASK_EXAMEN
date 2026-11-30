
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        try:
            nombre = request.form["nombre"].strip()
            edad = int(request.form["edad"])
            cantidad = int(request.form["cantidad"])

            if not nombre or edad < 0 or cantidad <= 0:
                raise ValueError

            precio = 9000
            total = precio * cantidad

            if edad < 18:
                porcentaje = 0
            elif edad <= 30:
                porcentaje = 15
            else:
                porcentaje = 25

            descuento = total * porcentaje / 100
            total_pagar = total - descuento

            resultado = {
                "nombre": nombre,
                "total": total,
                "porcentaje": porcentaje,
                "descuento": descuento,
                "total_pagar": total_pagar
            }

        except ValueError:
            error = "Ingresa datos válidos."

    return render_template(
        "ejercicio1.html",
        resultado=resultado,
        error=error
    )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None

    if request.method == "POST":
        usuario = request.form["usuario"].strip()
        clave = request.form["clave"]

        if usuario == "juan" and clave == "admin":
            mensaje = "Bienvenido administrador juan"

        elif usuario == "pepe" and clave == "user":
            mensaje = "Bienvenido usuario pepe"

        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template(
        "ejercicio2.html",
        mensaje=mensaje
    )


if __name__ == "__main__":
    app.run(debug=True)
