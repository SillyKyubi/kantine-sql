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
    #test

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


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        navn = request.form["navn"]
        brukernavn = request.form["brukernavn"]
        passord = request.form["passord"]

        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO brukere (navn, brukernavn, passord) VALUES (%s, %s, %s)",
            (navn, brukernavn, passord)
        )
        conn.commit()
        cur.close()
        conn.close()

        return redirect("/login")
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    feil = None
    if request.method == "POST":
        brukernavn = request.form["brukernavn"]
        passord = request.form["passord"]

        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            "SELECT navn FROM brukere WHERE brukernavn=%s AND passord=%s",
            (brukernavn, passord)
        )
        user = cur.fetchone()
        cur.close()
        conn.close()

        if user:
            return f"Hei {user[0]}!"
        else:
            feil = "Feil brukernavn eller passord"

    return render_template("login.html", feil=feil)

if __name__ == "__main__":
    app.run(debug=True, port=5005)
