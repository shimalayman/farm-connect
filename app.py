from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class Farmer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

class Aggregator(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

# Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/farmer-login.html', methods=['GET', 'POST'])
def farmer_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        farmer = Farmer.query.filter_by(username=username, password=password).first()
        if farmer:
            flash('Login successful!', 'success')
            return redirect(url_for('farmer_dashboard'))
        else:
            flash('Invalid credentials', 'danger')
    return render_template('farmer_login.html')

@app.route('/aggregator-login.html', methods=['GET', 'POST'])
def aggregator_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        aggregator = Aggregator.query.filter_by(username=username, password=password).first()
        if aggregator:
            flash('Login successful!', 'success')
            return redirect(url_for('aggregator_dashboard'))
        else:
            flash('Invalid credentials', 'danger')
    return render_template('aggregator_login.html')

@app.route('/farmer-dashboard')
def farmer_dashboard():
    return 'Farmer Dashboard'

@app.route('/aggregator-dashboard')
def aggregator_dashboard():
    return 'Aggregator Dashboard'

if __name__ == '__main__':
    db.create_all()
    app.run(debug=True)
