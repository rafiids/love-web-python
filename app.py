from flask import Flask, render_template_string

app = Flask(__name__)

# Template HTML + CSS + JavaScript untuk animasi Love
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Python Love Animation</title>
    <style>
        body {
            margin: 0;
            height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            background-color: #1a1a2e;
            color: white;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            overflow: hidden;
        }
        .heart {
            position: relative;
            width: 100px;
            height: 100px;
            background-color: #ff2e63;
            transform: rotate(-45deg);
            animation: beat 1s infinite;
            box-shadow: 0 0 40px #ff2e63;
            cursor: pointer;
        }
        .heart::before,
        .heart::after {
            content: "";
            position: absolute;
            width: 100px;
            height: 100px;
            background-color: #ff2e63;
            border-radius: 50%;
        }
        .heart::before {
            top: -50px;
            left: 0;
        }
        .heart::after {
            top: 0;
            left: 50px;
        }
        @keyframes beat {
            0%, 100% {
                transform: rotate(-45deg) scale(1);
            }
            50% {
                transform: rotate(-45deg) scale(1.25);
            }
        }
        h2 {
            margin-top: 80px;
            letter-spacing: 2px;
            font-weight: 300;
            color: #eaeaea;
        }
    </style>
</head>
<body>

    <div class="heart" onclick="ubahPesan()"></div>
    <h2 id="teks">Dibuat oleh rafii ❤️</h2>

    <script>
        const pesan = [
            "pencet ini,dari rafii ❤️",
            "I Love You! 💖",
            "Semangat Belajarnya ya! 🚀",
            "Have a Great Day! ✨"
        ];
        let index = 0;

        function ubahPesan() {
            index = (index + 1) % pesan.length;
            document.getElementById("teks").innerText = pesan[index];
        }
    </script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    print("Server berjalan! Akses lewat IP lokal di port 5000")
    app.run(host="0.0.0.0", port=5000, debug=True)