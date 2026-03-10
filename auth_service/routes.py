from flask import request, jsonify
from models import db, User

def register_routes(app):

    @app.route('/register', methods=['POST'])
    def register():

        data = request.json

        user = User(
            username=data['username'],
            email=data['email'],
            password=data['password']
        )

        db.session.add(user)
        db.session.commit()

        return jsonify({"message":"User created"})


    @app.route('/login', methods=['POST'])
    def login():

        data = request.json

        user = User.query.filter_by(email=data['email']).first()

        if user:
            return jsonify({"message":"Login successful"})

        return jsonify({"message":"Invalid credentials"})