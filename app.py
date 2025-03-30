from flask import Flask, render_template, send_file
import pdfkit
import tempfile
import os
import json

app = Flask(__name__)

def load_cv_data():
    """Load CV data from JSON file"""
    with open('cv_data.json', 'r') as f:
        return json.load(f)

# Load CV data from JSON file
try:
    cv_data = load_cv_data()
except Exception as e:
    print(f"Error loading CV data: {e}")
    cv_data = {}
    # If there's an error loading the JSON file, we'll show an empty CV
@app.route('/')
def index():
    return render_template('cv.html', cv=cv_data)

@app.route('/download-pdf')
def download_pdf():
    # Generate PDF from the HTML template
    html = render_template('cv.html', cv=cv_data)
    
    # Configure PDF options
    options = {
        'page-size': 'A4',
        'margin-top': '0.75in',
        'margin-right': '0.75in',
        'margin-bottom': '0.75in',
        'margin-left': '0.75in',
        'encoding': 'UTF-8',
        'no-outline': None
    }
    
    # Create a temporary file
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
    temp_file.close()
    
    try:
        # Generate PDF using pdfkit
        pdfkit.from_string(html, temp_file.name, options=options)
        
        # Send the PDF file
        return send_file(
            temp_file.name,
            mimetype='application/pdf',
            as_attachment=True,
            download_name='patrick_mwila_cv.pdf'
        )
    finally:
        # Clean up the temporary file after sending
        if os.path.exists(temp_file.name):
            os.unlink(temp_file.name)

if __name__ == '__main__':
    app.run(debug=True)
