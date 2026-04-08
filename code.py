from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(_name_)
CORS(app) # Taaki Frontend connect ho sake

# Database Configuration (SQLite use kar rahe hain simple rakhne ke liye)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blood_bank.db'
db = SQLAlchemy(app)

# --- Models ---
class BloodInventory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    blood_group = db.Column(db.String(5), unique=True, nullable=False)
    units = db.Column(db.Integer, default=0)

class DonationRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_name = db.Column(db.String(100), nullable=False)
    blood_group = db.Column(db.String(5), nullable=False)
    urgency = db.Column(db.String(20)) # Normal, Critical
    status = db.Column(db.String(20), default="Pending")

# Database initialize karne ke liye function
with app.app_context():
    db.create_all()

# --- Routes ---

# 1. Get Blood Stock
@app.route('/api/stock', methods=['GET'])
def get_stock():
    stocks = BloodInventory.query.all()
    output = [{"blood_group": s.blood_group, "units": s.units} for s in stocks]
    return jsonify(output)

# 2. Raise Blood Request
@app.route('/api/request', methods=['POST'])
def create_request():
    data = request.get_json()
    new_req = DonationRequest(
        patient_name=data['name'],
        blood_group=data['blood_group'],
        urgency=data['urgency']
    )
    db.session.add(new_req)
    db.session.commit()
    return jsonify({"message": "Request Raised Successfully!"}), 201

if _name_ == '_main_':
    app.run(debug=True)
