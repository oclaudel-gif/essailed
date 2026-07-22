from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

# Date cible : 24 juin 2028 à 14h00
DATE_CIBLE = datetime(2028, 6, 24, 14, 0, 0)


@app.route("/")
def index():
    """Affiche la page HTML avec le compte à rebours."""
    return render_template("index.html", date_cible=DATE_CIBLE.strftime("%d %B %Y à %H:%M:%S"))


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
