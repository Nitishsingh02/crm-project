from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.secret_key = "secret123"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)

class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    phone = db.Column(db.String(20))

USER = {"email": "admin@gmail.com", "password": "1234"}

@app.route("/", methods=["GET","POST"])
def login():
    try:
        if request.method == "POST":
            if request.form["email"] == USER["email"] and request.form["password"] == USER["password"]:
                session["user"] = request.form["email"]
                return redirect("/dashboard")
        return render_template("login.html")
    except Exception as e:
        return str(e)

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    data = Customer.query.all()
    return render_template("dashboard.html", data=data)

@app.route("/add", methods=["GET","POST"])
def add():
    if request.method == "POST":
        new_data = Customer(
            name=request.form["name"],
            email=request.form["email"],
            phone=request.form["phone"]
        )
        db.session.add(new_data)
        db.session.commit()
        return redirect("/dashboard")
    return render_template("add.html")

@app.route("/delete/<int:id>")
def delete(id):
    data = Customer.query.get(id)
    db.session.delete(data)
    db.session.commit()
    return redirect("/dashboard")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
