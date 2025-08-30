from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# Lista de transacciones
transacciones = []
categorias = ["Food", "Transport", "Entertainment", "Salary", "Taxes", "Others"]

# Ruta principal: pantalla de inicio + dashboard dinámico
@app.route("/")
def index():
    # Calculamos totales y balance
    total_ingresos = sum(t["monto"] for t in transacciones if t["tipo"] == "ingreso")
    total_gastos = sum(t["monto"] for t in transacciones if t["tipo"] == "gasto")
    balance = total_ingresos - total_gastos

    # Sumamos gastos por categoría
    categorias_gastos = {c: 0 for c in categorias}
    for t in transacciones:
        if t["tipo"] == "gasto":
            categorias_gastos[t["categoria"]] += t["monto"]

    return render_template(
        "index.html",
        transacciones=transacciones,
        ingresos=total_ingresos,
        gastos=total_gastos,
        balance=balance,
        categorias=categorias,
        categorias_gastos=categorias_gastos
    )

# Ruta para agregar transacciones
@app.route("/agregar", methods=["POST"])
def agregar():
    tipo = request.form.get("tipo")
    descripcion = request.form.get("descripcion")
    monto = request.form.get("monto")
    categoria = request.form.get("categoria", "Others")
    
    # Validación mínima
    if not tipo or not descripcion or not monto:
        return redirect(url_for("index"))
    
    try:
        monto = float(monto)
    except ValueError:
        return redirect(url_for("index"))

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    transacciones.append({
        "tipo": tipo,
        "descripcion": descripcion,
        "monto": monto,
        "categoria": categoria,
        "fecha": fecha
    })
    return redirect(url_for("index"))

# Ruta para Alerts & Reminders
@app.route("/alerts")
def alerts():
    return """
    <h1>Alerts & Reminders Coming Soon!</h1>
    <p>This is a placeholder for your alerts section.</p>
    <button onclick="window.location.href='/'">Back to Home</button>
    """

if __name__ == "__main__":
    app.run(debug=True)











