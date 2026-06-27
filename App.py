from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from datetime import datetime

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["expense_tracker_db"]
collection = db["expenses"]

@app.route("/")
def index():
    all_expenses = list(collection.find())
    
    # flot convert
    total = 0
    for exp in all_expenses:
        try:
            total += float(exp.get("amount", 0))
        except (ValueError, TypeError):
            pass
            
    return render_template("index.html", expenses=all_expenses, total=total)

@app.route("/add", methods=["POST"])
def add_expense():
    data = request.json
    title = data.get("title")
    amount = data.get("amount")
    category = data.get("category")
    
    if title and amount:
        new_expense = {
            "date":datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "title": str(title),
            "amount": float(amount), # JavaScript string
            "category": str(category)
        }
        collection.insert_one(new_expense)
        return jsonify({"status": "success", "message": "Expense added successfully!","date":new_expense["date"]})
    
    return jsonify({"status": "error", "message": "Invalid data!"}), 400

if __name__ == "__main__":
    app.run(debug=True)