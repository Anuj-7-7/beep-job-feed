from pathlib import Path

from flask import Flask, jsonify, request

from jobfeed.feed import load, search

DATA_PATH = Path(__file__).parent / "data" / "jobs.json"

app = Flask(__name__)
JOBS = load(DATA_PATH)


@app.get("/jobs")
def jobs():
    results = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"))
    return jsonify(results)