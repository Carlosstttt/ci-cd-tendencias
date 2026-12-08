from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Landing CI/CD</title>
        <style>
            body { font-family: sans-serif; text-align: center; margin-top: 100px; background: #f4f4f9; }
            .card { background: white; padding: 40px; border-radius: 10px; display: inline-block; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>¡Landing Page Activa!</h1>
            <p>Desplegada con Flask desde la raíz para el ejercicio de CI/CD.</p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)