from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
<!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Flask Demo</title>

        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #1e1e2f;
                color: white;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }

            .container {
                background-color: #2d2d44;
                padding: 40px;
                border-radius: 20px;
                text-align: center;
                box-shadow: 0 0 20px #00000050;
            }

            h1 {
                color: #8b8bff;
            }

            p {
                font-size: 18px;
                color: #cccccc;
            }

            button {
                background-color: #6c63ff;
                color: white;
                border: none;
                padding: 12px 25px;
                border-radius: 10px;
                font-size: 16px;
                cursor: pointer;
                margin-top: 15px;
            }

            button:hover {
                background-color: #5148d8;
            }
        </style>
    </head>

    <body>
        <div class="container">
            <h1>Flask работает</h1>успешно запущен (чуитс).
            <p>Это страница для ВАЙБкодинга (вайбик) Flask.</p>
            <p>Сервер </p>

            <button onclick="alert('приложение работает')">
                btn
            </button>
        </div>
    </body>
    </html>
    """
if __name__ == "__main__":
    app.run(debug=False)
