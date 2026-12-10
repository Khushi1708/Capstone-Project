"""Vercel entry point: exposes the Flask `app` defined in webapp.py."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from webapp import app  # noqa: E402,F401  (Vercel serves the WSGI object named `app`)
