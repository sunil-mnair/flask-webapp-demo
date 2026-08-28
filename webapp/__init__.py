from flask import Flask,request,render_template,jsonify 
import os 

# Creating an Object of the Flask App 
app = Flask(__name__) 

project_dir = os.path.dirname(os.path.abspath(__file__)) 

@app.route("/") 
def index(): 
    name = "Your Name" 
    return render_template("index.html", getname=name)