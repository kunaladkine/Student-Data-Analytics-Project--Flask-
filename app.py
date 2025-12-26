from flask import Flask, render_template, request, send_file
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["file"]

    if not file:
        return "Please upload a CSV file!"

    # Read CSV
    data = pd.read_csv(file)

    # Statistics
    subjects = data.columns[1:]
    avg_score = data[subjects].mean()
    max_score = data[subjects].max()
    min_score = data[subjects].min()

    # Save chart to TEMP folder for vercel
    chart_path = "/tmp/chart.png"
    plt.figure()
    avg_score.plot(kind="bar")
    plt.title("Average Marks per Subject")
    plt.savefig(chart_path)
    plt.close()

    return render_template("result.html",
                           subjects=list(subjects),
                           avg=avg_score.round(2),
                           max=max_score,
                           min=min_score)

# Serve chart from temp folder
@app.route("/chart")
def chart():
    return send_file("/tmp/chart.png", mimetype="image/png")


# ❌ Remove app.run() before deploying to vercel
# if __name__ == "__main__":
#     app.run(debug=True)
