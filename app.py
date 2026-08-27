from flask import Flask, request, jsonify, render_template
import main
from analyzer.dashboard import export, get_dashboard_data

#global vars
latest_results = []

app = Flask(
    __name__,
    template_folder="frontend/templates",
    static_folder="frontend/static"
)

@app.route("/test")
def test():
    return "AI Shelf Backend Running!"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/run", methods=["POST"])
def run():
    global latest_results

    try:
        data = request.get_json()

        category = data["category"]
        brand = data["brand"]
        product = data["product"]

        latest_results = main.run_pipeline(
            category,
            brand,
            product
        )

        return jsonify({
            "status": "success"
        })

    except Exception as e:
        print("ERROR:", e)

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500
    
@app.route("/results")
def results():
    dashboard_data = get_dashboard_data(latest_results)
    return render_template(
        "results.html",
        results=latest_results,
        dashboard_data=dashboard_data
    )
@app.route("/charts")
def charts():
    dashboard_data = get_dashboard_data(latest_results)
    return render_template(
        "charts.html",
        dashboard_data=dashboard_data
    )
if __name__ == "__main__":
    app.run(debug=True)