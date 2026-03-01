from flask import Flask, request, render_template
import json
from nonfollowers import compute

app = Flask(__name__)

@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")

@app.route("/result", methods=['GET', 'POST'])
def result():
    following_file = request.files.get("following")
    followers_file = request.files.get("followers")

    if not following_file or not followers_file:
        return render_template("index.html", error="Please upload both JSON files")
    
    try:
        following_data = json.load(following_file)
        followers_data = json.load(followers_file)
    except Exception:
        return render_template("index.html", error="One of the files isn't valid JSON")
    
    results = compute(following_data, followers_data)

    return render_template("result.html", results=results)