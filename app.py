from flask import Flask, request, jsonify, render_template
import csv
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/donate', methods=['POST'])
def donate():
    data = request.get_json()
    file_exists = os.path.isfile('donors.csv')
    
    with open('donors.csv', mode='a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=["Name", "Blood Group", "City"])
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "Name": data['name'],
            "Blood Group": data['blood_group'],
            "City": data['city']
        })
    
    return jsonify({"message": "Donor details saved successfully!"})

@app.route('/search', methods=['POST'])
def search():
    data = request.get_json()
    results = []
    if os.path.exists('donors.csv'):
        with open('donors.csv', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["Blood Group"] == data["blood_group"] and row["City"].lower() == data["city"].lower():
                    results.append(row)
    return jsonify({"results": results})

if __name__ == '__main__':
    app.run(debug=True)
