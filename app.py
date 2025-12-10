# Import the Flask library and render_templates library
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

# Create a Flask app
app = Flask(__name__) #two underscores on each side of name 
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Define a route for the home page ("/")
@app.route('/')
def index():
    		return render_template()
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)

# Run the Flask app if this script is the main entry point. #two underscores on each side of name and main

if __name__ == "__main__":
    		app.run(debug=True)
