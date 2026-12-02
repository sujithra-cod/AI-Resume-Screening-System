from database import connect

def register(name,email,username,password):
    db=connect()
    db.execute(
        "INSERT INTO users(name,email,username,password) VALUES(?,?,?,?)",
        (name,email,username,password)
    )
    db.commit()
    db.close()

def login(username,password):
    db=connect()
    user=db.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username,password)
    ).fetchone()
    db.close()
    return user