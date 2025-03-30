from flask import Flask, render_template
import json

app = Flask(__name__)

# Load CV data at startup
try:
    with open('cv_data.json', 'r') as f:
        CV_DATA = json.load(f)
    print("Successfully loaded CV data")
except Exception as e:
    print(f"Error loading CV data: {e}")
    CV_DATA = {}

@app.route('/')
def index():
    return render_template('cv.html', cv=CV_DATA)

if __name__ == '__main__':
    app.run(debug=True)
