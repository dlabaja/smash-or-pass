from flask import Flask

app = Flask(__name__)


@app.route("/")
def main():  # put application's code here
    return "Main page"

@app.route("/register")
def register():
    return "Register"

@app.route("/login")
def login():
    return "Login"

@app.route("/create")
def create():
    return "Create new post"

@app.route("/post")
def post():
    return "Post with id"

@app.route("/profile")
def profile():
    return "Profile of..."

if __name__ == "__main__":
    app.run()
