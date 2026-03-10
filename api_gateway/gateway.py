from flask import Flask,request
import requests

app=Flask(__name__)

AUTH="http://localhost:5001"
PRODUCT="http://localhost:8000"

@app.route('/login',methods=['POST'])

def login():

    return requests.post(AUTH+"/login",json=request.json).json()

@app.route('/search')

def search():

    q=request.args.get("q")

    return requests.get(PRODUCT+"/search?q="+q).json()

app.run(port=5000)