from flask import Flask, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": ["http://127.0.0.1:5500", "http://localhost:5500"]}})

data = {"usersData": [{"id": "08696", "username": "Priya", "age": "24", "company": "Paytm", "department": "Marketing"}, {"id": "55296", "username": "Pratap", "age": "24", "company": "Myntra", "department": "IT"}, {"id": "86506", "username": "Ruchi", "age": "24", "company": "Nike", "department": "Finance"}, {"id": "056996", "username": "Veer", "age": "24", "company": "Toyota", "department": "Human Resource"}]}

@app.route("/users", methods=['GET'])
def allUsers():
    return render_template('index.html', users=data["usersData"])

if __name__ == "__main__":
    app.run(debug=True)