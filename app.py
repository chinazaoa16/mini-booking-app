from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "dev" 

# sample listings (hardcoded)
LISTINGS = [
    {"id": 1, "title": "Cozy Studio", "city": "New York", "price": 220, "desc": "Small studio in the heart of the city."},
    {"id": 2, "title": "Modern Loft", "city": "Chicago", "price": 180, "desc": "Spacious loft near downtown."},
    {"id": 3, "title": "Quiet Room", "city": "Austin", "price": 110, "desc": "Private room in a quiet neighborhood."},
]

BOOKINGS = []  # prototype storage (resets when app restarts)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/listings")
def listings():
    return render_template("listings.html", listings=LISTINGS)

@app.route("/listings/<int:listing_id>", methods=["GET", "POST"])
def listing_detail(listing_id):
    listing = next((l for l in LISTINGS if l["id"] == listing_id), None)
    if not listing:
        return "Listing not found", 404

    if request.method == "POST":
        # require mock login before booking
        username = session.get("username")
        if not username:
            return redirect(url_for("login"))

        BOOKINGS.append({
            "username": username,
            "listing_title": listing["title"],
            "check_in": request.form.get("check_in"),
            "check_out": request.form.get("check_out"),
        })
        return redirect(url_for("dashboard"))

    return render_template("listing_detail.html", listing=listing)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["username"] = request.form.get("username", "").strip()
        return redirect(url_for("dashboard"))
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    username = session.get("username")
    if not username:
        return redirect(url_for("login"))

    user_bookings = [b for b in BOOKINGS if b["username"] == username]
    return render_template("dashboard.html", username=username, bookings=user_bookings)

@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
