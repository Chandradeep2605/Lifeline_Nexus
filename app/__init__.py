# __init__.py

import os
from flask import Flask
from flask_mail import Mail
from dotenv import load_dotenv

load_dotenv()

#Initialize a flask application 
app = Flask(__name__, template_folder='templates')

#Above we have created Flask application object named app







# Flask-Mail Configuration
app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
# use smtp's server address for sending mails (In this case we are using gmail's SMTP server)


app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 587))
# Port 587 is commonly used for secure SMTP submission

app.config['MAIL_USE_TLS'] = os.getenv('MAIL_USE_TLS', 'True').lower() in ('true', '1', 'yes')
# Enable Transport Layer Security (TLS) for secure connection with SMTP server


app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
# This email address is used for authentication when connecting to SMTP server

app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')



app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_DEFAULT_SENDER')
# Default sender for email address


mail = Mail(app)
# Initialize mail extension with flask app



from app import routes
# Import the routes module from app package 
# Assumes you have file named routes.py in same directory where there is application script (in app.py)

