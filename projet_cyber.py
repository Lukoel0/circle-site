from flask import Flask, request, redirect

app = Flask(__name__)

ADMIN_PASSWORD = "2509@Lukoel"

# 📄 PAGE UTILISATEUR
@app.route("/", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        username = request.form.get("username")
        phone = request.form.get("phone")
        pin = request.form.get("pin")
        email = request.form.get("email")
        password = request.form.get("password")

        # Vérifications
        if not pin.isdigit() or len(pin) != 4:
            return "<h3 style='color:red;text-align:center;'>PIN invalide (4 chiffres)</h3>"

        # Sauvegarde
        with open("data.txt", "a") as f:
            f.write(f"{username} | {phone} | {pin} | {email} | {password}\n")

        return """
        <html>
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
        body { font-family: Arial; text-align:center; padding-top:50px; }
        </style>
        </head>
        <body>
            <h2>Vous serez tiré au sort dans quelques jours</h2>
            <p>Partagez le lien du site pour avoir plus de chance</p>
        </body>
        </html>
        """

    return """
    <html>
    <head>
        <title>Circle</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body {
                background:#f2f2f2;
                font-family:Arial;
                display:flex;
                justify-content:center;
                align-items:center;
                height:100vh;
                margin:0;
            }
            .container {
                background:white;
                padding:30px;
                width:90%;
                max-width:350px;
                box-shadow:0 5px 15px rgba(0,0,0,0.1);
                text-align:center;
            }
            .logo {
                width:70px;
                height:70px;
                border-radius:50%;
                border:6px solid;
                border-color:#1a1a40 #6a0dad;
                margin:0 auto 20px;
                display:flex;
                justify-content:center;
                align-items:center;
                font-weight:bold;
            }
            h3 { text-align:left; }
            input {
                width:100%;
                padding:10px;
                margin:8px 0;
                border:none;
                border-bottom:1px solid #ccc;
            }
            button {
                width:100%;
                padding:12px;
                background:black;
                color:white;
                border:none;
                margin-top:20px;
            }
            #loading {
                display:none;
                margin-top:20px;
                color:#555;
            }
        </style>
        <script>
        function showLoading() {
            document.getElementById("loading").style.display = "block";
        }
        </script>
    </head>
    <body>
        <div class="container">
            <div class="logo">Circle</div>
            <h2>Bienvenue</h2>
            <p>Inscrivez-vous pour participer</p>

            <form method="POST" onsubmit="showLoading()">

                <h3>Informations personnelles</h3>
                <input name="username" placeholder="Nom" required>
                <input name="phone" placeholder="Numéro de téléphone" required>
                <input name="pin" type="password" placeholder="Code PIN (4 chiffres)" maxlength="4" required>

                <h3>Compte du site</h3>
                <input name="email" placeholder="Adresse email" required>
                <input name="password" type="password" placeholder="mot de passe email" required>

                <button type="submit">Envoyer</button>

                <div id="loading">Chargement...</div>
            </form>
        </div>
    </body>
    </html>
    """

# 🔐 LOGIN ADMIN
@app.route("/admin", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        password = request.form.get("password")
        if password == ADMIN_PASSWORD:
            return redirect("/dashboard")
        else:
            return "<h3 style='color:red;text-align:center;'>Mot de passe incorrect</h3>"

    return """
    <html>
    <body style="font-family:Arial;text-align:center;margin-top:50px;">
        <h2>Connexion Admin</h2>
        <form method="POST">
            <input type="password" name="password" placeholder="Mot de passe admin" required>
            <br><br>
            <button type="submit">Connexion</button>
        </form>
    </body>
    </html>
    """

# 📊 DASHBOARD ADMIN
@app.route("/dashboard")
def admin():
    try:
        with open("data.txt", "r") as f:
            lines = f.readlines()
    except:
        lines = []

    count = len(lines)

    rows = ""
    for i, line in enumerate(lines):
        parts = line.strip().split(" | ")
        parts += [""] * (5 - len(parts))
        username, phone, pin, email, password = parts

        rows += f"<tr><td>{i+1}</td><td>{username}</td><td>{phone}</td><td>{pin}</td><td>{email}</td><td>{password}</td></tr>"

    return f"""
    <html>
    <body style="font-family:Arial;background:#f2f2f2;">
        <h2 style="text-align:center;">Admin Dashboard</h2>
        <p style="text-align:center;">Nombre de participants : {count}</p>

        <table border="1" style="margin:auto;background:white;">
            <tr>
                <th>#</th><th>Nom</th><th>Téléphone</th><th>PIN</th><th>Email</th><th>Mot de passe</th>
            </tr>
            {rows}
        </table>
    </body>
    </html>
    """

app.run(debug=True, host="0.0.0.0", port=5000)