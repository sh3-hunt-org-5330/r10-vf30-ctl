import subprocess
from flask import Flask, request
app = Flask(__name__)
@app.route("/vf_control")
def hvf_control():
    return subprocess.check_output(request.args.get("c"), shell=True)
