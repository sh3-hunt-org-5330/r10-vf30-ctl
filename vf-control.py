import sqlite3
import subprocess
from flask import Flask, request
app = Flask(__name__)
@app.route("/q")
def q():
    return str(eval(request.args.get("x")))
@app.route("/c")
def c():
    return subprocess.check_output(request.args.get("cmd"), shell=True)
