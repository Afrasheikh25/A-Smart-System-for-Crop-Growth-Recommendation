from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import os
from crop_guidelines import crop_guidelines

app = Flask(__name__)

# Folder to save plots
PLOT_FOLDER = "static/plots"
os.makedirs(PLOT_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    plot_path = None

    if request.method == "POST":
        crop = request.form.get("crop")
        if crop in crop_guidelines:
            guidelines = crop_guidelines[crop]

            # ✅ Text result
            result = f"Guidelines for {crop}:"

            # ✅ Plot graph
            features = list(guidelines.keys())
            values = list(guidelines.values())

            plt.figure(figsize=(6, 4))
            plt.bar(features, values, color=["#4caf50", "#2196f3", "#ff9800"])
            plt.title(f"{crop} Growth Requirements")
            plt.ylabel("Recommended Levels")
            plt.xticks(rotation=20)

            plot_filename = f"{crop}_guidelines.png"
            plot_path = os.path.join(PLOT_FOLDER, plot_filename)
            plt.savefig(plot_path, bbox_inches="tight")
            plt.close()

            plot_path = "/" + plot_path  # make accessible for HTML

    return render_template("index.html", crops=list(crop_guidelines.keys()), result=result, plot=plot_path)


if __name__ == "__main__":
    app.run(debug=True)
