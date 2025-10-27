# from flask import Flask

# app = Flask(__name__)

# @app.route('/')
# def home():
#     return "Hello, Flask!"

# @app.route('/Products')
# def product():
#     return "This is Product Page!"

# if __name__ == '__main__':
#     app.run(debug=True, port=9032)


from flask import Flask, request, Response, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "Supersecrettolockthecredentialssonoonecanchangethedataofapplication"

# Homepage / Login Page
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "123":
            session["user"] = username
            return redirect(url_for("welcome"))
        else:
            return Response("Invalid Credentials", mimetype="text/plain")

    return '''
        <h2>Login Page</h2>
        <form method="POST">
            Username: <input type="text" name="username"> <br>
            Password: <input type="password" name="password"> <br>
            <input type="submit" value="Login">
        </form>
    '''

@app.route("/welcome")
def welcome():
    if "user" in session:
        return f'''
            <h2>Welcome, {session["user"]}!</h2>
            <a href="{url_for('logout')}">Logout</a>
        '''
    return redirect(url_for("login"))

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
