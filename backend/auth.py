from flask import Blueprint, request, jsonify
from database import connect

auth = Blueprint("auth", __name__)


@auth.route("/register", methods=["POST"])
def register():

    data = request.json

    name = data["name"]
    email = data["email"]
    username = data["username"]
    password = data["password"]

    db = connect()

    user = db.execute(
        "SELECT * FROM users WHERE username=?",
        (username,)
    ).fetchone()

    if user:
        db.close()
        return jsonify({
            "success": False,
            "message": "Username already exists"
        })

    db.execute(
        """
        INSERT INTO users
        (name,email,username,password)
        VALUES(?,?,?,?)
        """,
        (name, email, username, password)
    )

    db.commit()
    db.close()

    return jsonify({
        "success": True,
        "message": "Registration Successful"
    })


@auth.route("/login", methods=["POST"])
def login():

    data = request.json

    username = data["username"]
    password = data["password"]

    db = connect()

    user = db.execute(
        """
        SELECT * FROM users
        WHERE username=? AND password=?
        """,
        (username, password)
    ).fetchone()

    db.close()

    if user:
        return jsonify({
            "success": True,
            "username": user[3],
            "name": user[1]
        })

    return jsonify({
        "success": False,
        "message": "Invalid Username or Password"
    })