from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)

def load_workers():
    try:
        with open("workers.json", "r") as f:
            return json.load(f)
    except:
        return []

def save_workers(workers):
    with open("workers.json", "w") as f:
        json.dump(workers, f)

# ===== Login Page =====
@app.route("/", methods=["GET","POST"])
def login():

    if request.method == "POST":
        return redirect("/home")
    return render_template("login.html")

@app.route("/home")
def home_page():
    return render_template("home.html")


@app.route("/crop_info")
def crop_info():
    return render_template("crop_info.html")

@app.route("/irrigation")
def irrigation():
    return render_template("irrigation.html")


@app.route("/language")
def language():
    return render_template("language.html")  

@app.route("/settings")
def settings():
    return render_template("settings.html")

@app.route("/audio_guide")
def audio_guide():
    return render_template("audio_guide.html")

@app.route("/weather")
def weather():
    return render_template("weather.html")

@app.route("/irrigation_advice", methods=["GET","POST"])
def irrigation_advice():

    advice = ""

    
    weather_data = {
        "temperature": 29,   
        "humidity": 60,      
        "rain_tomorrow": False  
    }

    if request.method == "POST":
        crop = request.form["crop"]

        if weather_data["rain_tomorrow"]:
            advice = "🌧 Rain expected tomorrow → Don’t water today."

        else:
            if crop == "rice":
                advice = "💧 Rice needs high water. Keep field flooded."

            elif crop == "wheat":
                advice = "🌾 Wheat needs moderate irrigation every 10 days."

            elif crop == "maize":
                advice = "🌽 Maize needs watering during flowering stage."

            elif crop == "cotton":
                advice = "🌱 Cotton needs light irrigation every 7 days."

    return render_template("irrigation_advice.html", advice=advice)


@app.route("/workers")
def workers_page():
    workers = load_workers()
    return render_template("workers.html", workers=workers)

@app.route("/register_worker", methods=["GET", "POST"])
def register_worker_page():
    if request.method == "POST":
        name = request.form.get("name")
        department = request.form.get("department")
        experience = request.form.get("experience")

        try:
            salary = int(request.form['salary'])
        except ValueError:
            return "Invalid salary! Please enter a number only."

        worker = {
            "name": name,
            "department": department,
            "salary": salary,
            "experience": experience
        }

        workers = load_workers()
        workers.append(worker)
        save_workers(workers)

        return redirect("/workers")

    return render_template("register_worker.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        
        print("New User:", username, password)

        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/worker_profile/<int:index>")
def worker_profile(index):
    workers = load_workers()

    print("DEBUG workers:", workers)  

    if 0 <= index < len(workers):
        return render_template("worker_profile.html", worker=workers[index])

    return "❌ Worker not found"

@app.route("/hire/<name>")
def hire_worker(name):
    return render_template("success.html", name=name)

@app.route("/reminder_settings")
def reminder_settings():
    return render_template("reminder_settings.html") 

@app.route("/tools")
def tools():
    return render_template('tools.html')

@app.route("/rent/<tool>", methods=["GET", "POST"])
def rent_tool(tool):

    price_per_day = TOOL_PRICES.get(tool, 100)  # ✅ always defined

    if request.method == "POST":
        name = request.form.get("name")
        phone = request.form.get("phone")
        days = int(request.form.get("days") or 1)

        total_price = price_per_day * days

        booking = {
            "tool": tool,
            "name": name,
            "phone": phone,
            "days": days,
            "total_price": total_price
        }

        try:
            with open("bookings.json", "r") as f:
                bookings = json.load(f)
        except:
            bookings = []

        bookings.append(booking)

        with open("bookings.json", "w") as f:
            json.dump(bookings, f)

        return render_template(
            "booking_success.html",
            tool=tool,
            name=name,
            total_price=total_price
        )

    # ✅ THIS MUST ALWAYS BE HERE (outside if)
    return render_template(
        "rent_form.html",
        tool=tool,
        price_per_day=price_per_day
    )

@app.route("/admin/bookings")
def view_bookings():
    try:
        with open("bookings.json", "r") as f:
            bookings = json.load(f)
    except:
        bookings = []

    return render_template("admin_bookings.html", bookings=bookings)    

@app.route("/hire/<name>", methods=["POST"])
def hire(name):
    return f"✅ Message sent to {name}. Worker will be contacted soon!"  

@app.route("/test")
def test():
    workers = load_workers()
    return str(workers)   

TOOL_PRICES = {
    "tractor": 500,   # per day
    "shovel": 50,
    "seeder": 300,
    "pump": 200
}

@app.route("/soil_info")
def soil_info():
    return render_template("soil_info.html")

soil_data = {
    "clay": {
        "crops": ["Rice", "Sugarcane", "Wheat"],
        "water": "High",
        "season": "Monsoon",
        "profit": "Medium",
        "advice": "Clay soil retains water. Avoid over-irrigation."
    },
    "sandy": {
        "crops": ["Vegetables", "Groundnut", "Watermelon"],
        "water": "Low",
        "season": "Summer",
        "profit": "Medium-High",
        "advice": "Sandy soil drains fast. Irrigate frequently."
    },
    "loamy": {
        "crops": ["Wheat", "Cotton", "Vegetables"],
        "water": "Balanced",
        "season": "All seasons",
        "profit": "High",
        "advice": "Loamy soil is ideal for most crops."
    }
}

@app.route("/soil")
def soil():
    return render_template("soil.html")


@app.route("/get_soil_info", methods=["POST"])
def get_soil_info():
    soil_type = request.json["soil"]
    data = soil_data.get(soil_type, {})
    return jsonify(data)    


if __name__ == "__main__":
    app.run(debug=True, port=5001)