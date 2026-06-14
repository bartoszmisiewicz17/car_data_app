from flask import Flask, render_template, jsonify, request
from database import init_db, get_all_cars, get_car_by_id, search_cars, get_stats

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/cars")
def api_cars():
    sort_by = request.args.get("sort_by", "marka")
    order = request.args.get("order", "asc")
    cars = get_all_cars(sort_by=sort_by, order=order)
    return jsonify(cars)

@app.route("/api/cars/<int:car_id>")
def api_car(car_id):
    car = get_car_by_id(car_id)
    if car:
        return jsonify(car)
    return jsonify({"error": "Nie znaleziono samochodu"}), 404

@app.route("/api/search")
def api_search():
    query = request.args.get("q", "")
    cars = search_cars(query)
    return jsonify(cars)

@app.route("/api/stats")
def api_stats():
    stats = get_stats()
    return jsonify(stats)

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
