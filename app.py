from flask import Flask, render_template
import json
import os

app = Flask(__name__)

# Cache with timestamp
CV_DATA = {}
LAST_MODIFIED = 0

def get_cv_data():
    global CV_DATA, LAST_MODIFIED
    current_mtime = os.path.getmtime('cv_data.json')
    
    if current_mtime > LAST_MODIFIED:
        try:
            with open('cv_data.json', 'r') as f:
                CV_DATA = json.load(f)
            LAST_MODIFIED = current_mtime
            print("Reloaded CV data")
        except Exception as e:
            print(f"Error loading CV data: {e}")
    
    return CV_DATA

@app.route('/')
def index():
    cv_data = get_cv_data()  # Will reload only if file changed
    return render_template('cv.html', cv=cv_data)

if __name__ == '__main__':
    app.run(debug=True)