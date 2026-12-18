"""Package initialization for the Accounts service."""
import os
from flask import Flask
from flask_talisman import Talisman
from flask_cors import CORS

app = Flask(__name__)

# Security headers via Flask-Talisman
talisman = Talisman(app, force_https=False)

# Cross-Origin Resource Sharing (CORS) policy
CORS(app)

from service import routes, models  # noqa: E402, F401
