# Sistema Académico con `while` (Python y Flask)

**Integrantes:** Erick David Allaica Pilataxi, Freddy Ortiz  
**Institución:** Escuela Superior Politécnica de Chimborazo (ESPOCH) — PAO 1  

---

## Descripción del proyecto

Este proyecto implementa un **Sistema Académico** capaz de evaluar a varios estudiantes en una sola ejecución mediante un ciclo repetitivo mientras (`while`). Para cada estudiante se registran:

- Nombre y apellido
- Nota de medio ciclo (sobre 10)
- Nota de fin de ciclo (sobre 10)
- Puntaje de asistencia (sobre 100)
- Nota de recuperación (sobre 10), cuando el estudiante cumple con la asistencia mínima (`>= 75%`) y su promedio de ciclo está entre `4` y `< 7`

El sistema evalúa cada caso según el algoritmo:
- **Reprueba por faltas** (`asistencia < 75%`)
- **Reprueba por notas** (`promedio_ciclo < 4`)
- **Aprueba** (`promedio_ciclo >= 7`)
- **Prueba de recuperación** (`4 <= promedio_ciclo < 7`), calculando `promedio_recuperacion = (promedio_ciclo + nota_recuperacion) / 2` (`>= 7` aprueba, `< 7` reprueba)

Al finalizar, se muestra el **total de estudiantes ingresados**, el **total de aprobados** y el **total de reprobados**.

---

## Estructura del repositorio

```text
sistema-academico/
├── README.md
├── app.py
├── requirements.txt
└── templates/
    └── index.html
```

---

## Cómo ejecutar el proyecto en macOS

1. Abre la **Terminal** y entra a la carpeta del proyecto:
   ```bash
   cd ~/Desktop/mi_proyecto
   ```
2. Crea y activa un entorno virtual:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Inicia la aplicación con Gunicorn:
   ```bash
   PORT=5000 gunicorn app:app
   ```
5. Abre **Google Chrome** en `http://127.0.0.1:5000`.

## Aplicación en vivo
https://sistema-academico-nizf.onrender.com
