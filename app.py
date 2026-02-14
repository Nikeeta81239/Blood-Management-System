# app.py
from flask import Flask, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from sqlalchemy import text
import os

app = Flask(__name__, static_folder=".", static_url_path="")
CORS(app)

# ================= MYSQL CONFIG =================
app.config['SQLALCHEMY_DATABASE_URI'] = (
    "mysql+pymysql://root:dbms123456789%40%23@localhost:3306/blood_management"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ================= MODELS =================

class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), default="donor")

class Donor(db.Model):
    __tablename__ = "donors"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    blood_group = db.Column(db.String(10), nullable=False)
    city = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(15), nullable=False)

class BloodRequest(db.Model):
    __tablename__ = "blood_requests"
    id = db.Column(db.Integer, primary_key=True)
    patient_name = db.Column(db.String(100), nullable=False)
    blood_group = db.Column(db.String(10), nullable=False)
    hospital = db.Column(db.String(100), nullable=False)
    contact = db.Column(db.String(15), nullable=False)

class Contact(db.Model):
    __tablename__ = "contacts"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    message = db.Column(db.String(300), nullable=False)

# ================= ROUTES =================

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory(".", path)

@app.route("/db-test")
def db_test():
    try:
        db.session.execute(text("SELECT 1"))
        return "✅ Database connected successfully!"
    except Exception as e:
        return str(e)

# ---------- AUTH ----------

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"message": "Email already exists"}), 409

    user = User(
        name=data["name"],
        email=data["email"],
        password=data["password"],
        role=data.get("role", "donor")
    )
    db.session.add(user)
    
    if data.get("role") == "donor":
        donor = Donor(
            name=data["name"],
            blood_group=data.get("blood_group", "O+"),
            city=data.get("city", "Unknown"),
            phone=data.get("phone", "Unknown")
        )
        db.session.add(donor)
        
    db.session.commit()
    return jsonify({"message": "Registration successful"}), 201

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    user = User.query.filter_by(
        email=data["email"],
        password=data["password"]
    ).first()
    if user:
        return jsonify({"message": "Login successful", "role": user.role})
    return jsonify({"message": "Invalid credentials"}), 401

# ---------- DONOR ----------

@app.route("/donor", methods=["POST"])
def add_donor():
    donor = Donor(**request.json)
    db.session.add(donor)
    db.session.commit()
    return jsonify({"message": "Donor added"}), 201

@app.route("/donors", methods=["GET"])
def get_donors():
    donors = Donor.query.all()
    return jsonify([
        {"name": d.name, "blood_group": d.blood_group, "city": d.city, "phone": d.phone} 
        for d in donors
    ])

# ---------- BLOOD REQUEST ----------

@app.route("/blood-request", methods=["POST"])
def blood_request():
    req = BloodRequest(**request.json)
    db.session.add(req)
    db.session.commit()
    return jsonify({"message": "Blood request submitted"}), 201

@app.route("/requests", methods=["GET"])
def get_requests():
    return jsonify([
        {"patient_name": r.patient_name, "blood_group": r.blood_group,
         "hospital": r.hospital, "contact": r.contact} 
        for r in BloodRequest.query.all()
    ])

# ---------- CONTACT ----------

@app.route("/contact", methods=["POST"])
def contact():
    msg = Contact(**request.json)
    db.session.add(msg)
    db.session.commit()
    return jsonify({"message": "Message sent"}), 201

# ================= RUN =================
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
