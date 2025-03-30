from flask import Flask, render_template, send_file
import pdfkit
import tempfile
import os

app = Flask(__name__)

# Your CV data
cv_data = {
    'name': 'PATRICK MWILA',
        'contact': {
            'phone': '+260-972-338-617',
            'email': 'patrickmwila.org@gmail.com',
            'twitter': '@ndinecoder',
            'website': 'https://patrickmwila.ictaz.org.zm'
        },
        'title': 'TECH ENTHUSIAST, RESEARCHER & TEACHER',
        'summary': 'I am a technology enthusiast obsessed with automating my workflows. Currently, I work for and provide services to The Information and Communications Technology Association of Zambia (ICTAZ).',
        'projects': [
            {
                'name': 'PatrickBlogSite',
                'description': 'My modern, Flask-based portfolio and blog website designed for professional presentation and content management.',
                'links': {
                    'site': 'https://patrickmwila.ictaz.org.zm',
                    'source': 'https://github.com/patrickmwila/PatrickBlogSite.git'
                }
            },
            {
                'name': 'ICTAZ Registration GUI Debugger',
                'description': 'A script that automates the process of debugging registration errors when a client attempts to submit and pay from the Legacy ICTAZ membership portal (https//membership.ictaz.org.zm).',
                'links': {
                    'app': 'https://clearerrors.ictaz.org.zm'
                }
            },
            {
                'name': 'Lusaka Internet Meetup Page',
                'description': 'Designed and Configured the 2024 Lusaka Internet Meetup Page for Bloggers of Zambia, using Bakery Page Builder.',
                'links': {
                    'page': 'https://bloggersofzambia.org/lusaka-internet-meet-up'
                }
            },
            {
                'name': 'ndineBudgetor',
                'description': 'A personal finance tracking web application built with Flask and Bootstrap.',
                'links': {
                    'app': 'https://ndinebudgetor.ictaz.org.zm',
                    'source': 'https://github.com/patrickmwila/ndineBudgetor.git'
                }
            }
        ],
        'experience': [
            {
                'title': 'Acting ICT Innovations & Administrator',
                'company': 'ICT Association of Zambia',
                'period': 'October 2024 - Present',
                'description': 'In this role, I lead efforts to coordinate IT infrastructure, implement solutions tailored to organizational needs, and provide consultancy on technological tools that enhance the efficiency of end-to-end operations and events.'
            },
            {
                'title': 'Management Trainee',
                'company': 'ICT Association of Zambia',
                'period': 'February 2024 - October 2024',
                'achievements': [
                    'Set up and configured the first Electronic Voting System used during the ICTAZ April 2024 AGM in Livingstone.',
                    'Designed and implemented the first back-office web application (ICTAZ Registration GUI Debugger).',
                    'Collaborated on the design of the Software Requirements and Specification Document for the ICTAZ Event Management System.'
                ]
            },
            {
                'title': 'Intern',
                'company': 'ICT Association of Zambia',
                'period': 'January 2024 - February 2024',
                'achievements': [
                    'Learned and implemented fundamental concepts of customer service.',
                    'Automated error resolution processes during customer registration.',
                    'Demonstrated Linux server troubleshooting expertise.'
                ]
            },
            {
                'title': 'Student Teacher',
                'company': 'Northmead Secondary School',
                'period': 'February 2024 - April 2024',
                'achievements': [
                    'Taught computer studies and mathematics.',
                    'Created schemes of work, records of work, and lesson plans.',
                    'Assessed student performance.',
                    'Managed school activities.'
                ]
            },
            {
                'title': 'Awarded Paid Student Portal Developer',
                'company': 'The University Of Zambia (UNZA)',
                'period': 'July 2023 - October 2023',
                'description': 'Worked closely with a masters student to investigate the feasibility of designing and implementing a national scholarly research portal.'
            }
        ],
        'education': [
            {
                'institution': 'The University of Zambia',
                'degree': 'Bachelor of Information and Communication Technologies in Education (B.ICTs.Ed)',
                'major': 'ICTs with Mathematics'
            },
            {
                'institution': 'Mpongwe Boarding Secondary School',
                'degree': 'Grade 12 Certificate'
            }
        ],
        'references': [
            {
                'name': 'Chellah Silavwe',
                'title': 'CEO & Registrar @ ICTAZ',
                'phone': '+260 968 372 929',
                'email': 'Chella.Silavwe@ictaz.org.zm'
            },
            {
                'name': 'Eltone Makaliki',
                'title': 'ICT and Project Management Professional @ NAPSA',
                'phone': '+260 966 157 164',
                'email': 'eltonemakaliki@gmail.com'
            },
            {
                'name': 'Lighton Phiri, PhD',
                'title': 'Lecturer @ UNZA - Department of Library & Information Science',
                'phone': '+260 961 352 662',
                'email': 'lighton.phiri@unza.zm'
            }
        ]
    }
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
