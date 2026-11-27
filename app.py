from flask import Flask, render_template, request, redirect
import mysql.connector
from data import VARER
from data import MENY
#Denne funksjonen tar et malenavn som argument og returnerer
#innholdet (html) som skal sendes til klienten
app = Flask(__name__)

def get_conn():
    return mysql.connector.connect(
        host="localhost",
        user="malin",
        password="C9Shark1Lover124_",
        database="login"
    )

# routes??? idk..
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/meny')
def hovedmeny():
    return render_template('meny.html', meny=MENY)

@app.route('/varer')
def varer():
    return render_template('varer.html', varer=VARER)

@app.route('/kontakt')
def kontakter():
    return render_template('kontakt.html')

@app.route("/login")
def login():
    return render_template('login.html')

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        navn = request.form["navn"]
        brukernavn = request.form["brukernavn"]
        passord = request.form["passord"]
        adresse = request.form["adresse"]

        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO brukere (navn, brukernavn, passord, adresse) VALUES (%s, %s, %s, %s)",
            (navn, brukernavn, passord, adresse)
        )
        conn.commit()
        cur.close()
        conn.close()
        return redirect("/login")
    
    return render_template("register.html")


if __name__ == "__main__":
    app.run(debug=True, port=5005)
