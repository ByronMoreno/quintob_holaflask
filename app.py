from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi App Flask</title>

    <!-- Bootstrap -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;500;700&display=swap" rel="stylesheet">

    <style>
        body {
            margin: 0;
            padding: 0;
            font-family: 'Poppins', sans-serif;
            height: 100vh;
            background: linear-gradient(135deg, #1e3c72, #2a5298);
            display: flex;
            justify-content: center;
            align-items: center;
            overflow: hidden;
        }

        .card-custom {
            background: rgba(255,255,255,0.12);
            backdrop-filter: blur(10px);
            border-radius: 25px;
            padding: 50px;
            width: 90%;
            max-width: 700px;
            text-align: center;
            color: white;
            box-shadow: 0 8px 32px rgba(0,0,0,0.3);
            animation: fadeIn 1.5s ease;
        }

        h1 {
            font-size: 3rem;
            font-weight: 700;
        }

        p {
            font-size: 1.2rem;
            margin-top: 20px;
            color: #f1f1f1;
        }

        .btn-custom {
            margin-top: 30px;
            padding: 12px 30px;
            border-radius: 50px;
            font-size: 1rem;
            font-weight: 500;
            background: white;
            color: #1e3c72;
            border: none;
            transition: 0.3s;
        }

        .btn-custom:hover {
            transform: scale(1.05);
            background: #f1f1f1;
        }

        .circulo {
            position: absolute;
            border-radius: 50%;
            background: rgba(255,255,255,0.08);
            animation: flotar 10s infinite linear;
        }

        .c1 {
            width: 200px;
            height: 200px;
            top: 10%;
            left: 5%;
        }

        .c2 {
            width: 300px;
            height: 300px;
            bottom: 5%;
            right: 10%;
        }

        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes flotar {
            0% {
                transform: translateY(0px) rotate(0deg);
            }
            50% {
                transform: translateY(-20px) rotate(180deg);
            }
            100% {
                transform: translateY(0px) rotate(360deg);
            }
        }
    </style>
</head>
<body>

    <div class="circulo c1"></div>
    <div class="circulo c2"></div>

    <div class="card-custom">
        <h1>🚀 Bienvenido a Flask</h1>

        <p>
            Tu aplicación Flask está funcionando correctamente
            en el puerto <strong>6000</strong>.
        </p>

        <button class="btn-custom" onclick="mostrarMensaje()">
            Haz Click
        </button>
    </div>

    <script>
        function mostrarMensaje() {
            alert("¡Hola desde Flask con Python! 🐍");
        }
    </script>

</body>
</html>
"""

@app.route("/")
def inicio():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)