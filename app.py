import os
from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "clave-secreta-sistema-academico-2026")


def calcular_resumen(estudiantes):
    total = len(estudiantes)
    aprobados = sum(1 for est in estudiantes if est["aprobo"])
    reprobados = total - aprobados
    return {
        "total": total,
        "aprobados": aprobados,
        "reprobados": reprobados,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    if "estudiantes" not in session:
        session["estudiantes"] = []

    pendiente = session.get("pendiente_recuperacion")
    error = None

    if request.method == "POST":
        accion = request.form.get("accion", "evaluar")

        if accion == "limpiar":
            session["estudiantes"] = []
            session.pop("pendiente_recuperacion", None)
            session.modified = True
            return redirect(url_for("index"))

        if accion == "recuperacion" and pendiente:
            try:
                nota_rec = float(request.form.get("nota_recuperacion", ""))
                if not (0 <= nota_rec <= 10):
                    error = "La nota de recuperación debe estar entre 0 y 10."
                else:
                    promedio_ciclo = pendiente["promedio_ciclo"]
                    promedio_rec = round((promedio_ciclo + nota_rec) / 2, 2)
                    aprobo = promedio_rec >= 7.0
                    estado = (
                        "Aprueba con la prueba de recuperación"
                        if aprobo
                        else "Reprueba por notas con examen de recuperación"
                    )
                    mensaje = f"El estudiante {pendiente['nombre']} {pendiente['apellido']} {estado.lower()}"

                    registro = {
                        "nombre": pendiente["nombre"],
                        "apellido": pendiente["apellido"],
                        "nota_mc": pendiente["nota_mc"],
                        "nota_fc": pendiente["nota_fc"],
                        "asistencia": pendiente["asistencia"],
                        "nota_recuperacion": nota_rec,
                        "nota_final": promedio_rec,
                        "estado": estado,
                        "mensaje": mensaje,
                        "aprobo": aprobo,
                    }
                    estudiantes = session["estudiantes"]
                    estudiantes.append(registro)
                    session["estudiantes"] = estudiantes
                    session.pop("pendiente_recuperacion", None)
                    session.modified = True
                    return redirect(url_for("index"))
            except ValueError:
                error = "Ingrese un número válido para la nota de recuperación."

        elif accion == "evaluar":
            nombre = (request.form.get("nombre") or "").strip()
            apellido = (request.form.get("apellido") or "").strip()

            try:
                nota_mc = float(request.form.get("nota_mc", ""))
                nota_fc = float(request.form.get("nota_fc", ""))
                asistencia = float(request.form.get("asistencia", ""))
            except ValueError:
                error = "Por favor, ingrese valores numéricos válidos en notas y asistencia."
                return render_template(
                    "index.html",
                    estudiantes=session["estudiantes"],
                    resumen=calcular_resumen(session["estudiantes"]),
                    pendiente=session.get("pendiente_recuperacion"),
                    error=error,
                )

            if not nombre or not apellido:
                error = "Por favor, ingrese el nombre y el apellido del estudiante."
            elif not (0 <= nota_mc <= 10) or not (0 <= nota_fc <= 10):
                error = "Las notas de medio ciclo y fin de ciclo deben estar entre 0 y 10."
            elif not (0 <= asistencia <= 100):
                error = "La asistencia debe estar entre 0 y 100."
            else:
                session.pop("pendiente_recuperacion", None)

                if asistencia < 75:
                    estado = "Reprueba por faltas"
                    mensaje = f"El estudiante {nombre} {apellido} reprueba por faltas"
                    registro = {
                        "nombre": nombre,
                        "apellido": apellido,
                        "nota_mc": nota_mc,
                        "nota_fc": nota_fc,
                        "asistencia": asistencia,
                        "nota_recuperacion": "—",
                        "nota_final": round((nota_mc + nota_fc) / 2, 2),
                        "estado": estado,
                        "mensaje": mensaje,
                        "aprobo": False,
                    }
                    estudiantes = session["estudiantes"]
                    estudiantes.append(registro)
                    session["estudiantes"] = estudiantes
                    session.modified = True
                    return redirect(url_for("index"))

                promedio_ciclo = (nota_mc + nota_fc) / 2

                if promedio_ciclo < 4:
                    estado = "Reprueba por notas"
                    mensaje = f"El estudiante {nombre} {apellido} reprueba por notas"
                    registro = {
                        "nombre": nombre,
                        "apellido": apellido,
                        "nota_mc": nota_mc,
                        "nota_fc": nota_fc,
                        "asistencia": asistencia,
                        "nota_recuperacion": "—",
                        "nota_final": round(promedio_ciclo, 2),
                        "estado": estado,
                        "mensaje": mensaje,
                        "aprobo": False,
                    }
                    estudiantes = session["estudiantes"]
                    estudiantes.append(registro)
                    session["estudiantes"] = estudiantes
                    session.modified = True
                    return redirect(url_for("index"))

                if promedio_ciclo >= 7:
                    estado = "Aprueba con las notas del medio ciclo y fin de ciclo"
                    mensaje = f"El estudiante {nombre} {apellido} aprueba con las notas del medio ciclo y fin de ciclo"
                    registro = {
                        "nombre": nombre,
                        "apellido": apellido,
                        "nota_mc": nota_mc,
                        "nota_fc": nota_fc,
                        "asistencia": asistencia,
                        "nota_recuperacion": "—",
                        "nota_final": round(promedio_ciclo, 2),
                        "estado": estado,
                        "mensaje": mensaje,
                        "aprobo": True,
                    }
                    estudiantes = session["estudiantes"]
                    estudiantes.append(registro)
                    session["estudiantes"] = estudiantes
                    session.modified = True
                    return redirect(url_for("index"))

                session["pendiente_recuperacion"] = {
                    "nombre": nombre,
                    "apellido": apellido,
                    "nota_mc": nota_mc,
                    "nota_fc": nota_fc,
                    "asistencia": asistencia,
                    "promedio_ciclo": promedio_ciclo,
                }
                session.modified = True
                return redirect(url_for("index"))

    estudiantes = session.get("estudiantes", [])
    resumen = calcular_resumen(estudiantes)
    return render_template(
        "index.html",
        estudiantes=estudiantes,
        resumen=resumen,
        pendiente=session.get("pendiente_recuperacion"),
        error=error,
    )


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto, debug=False)
