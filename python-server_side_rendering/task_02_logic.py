#!/usr/bin/python3
"""Serve pages with a dynamically rendered list of items."""

import json
from pathlib import Path

from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def home():
    """Render the home page."""
    return render_template('index.html')


@app.route('/about')
def about():
    """Render the about page."""
    return render_template('about.html')


@app.route('/contact')
def contact():
    """Render the contact page."""
    return render_template('contact.html')


@app.route('/items')
def items():
    """Read the current item list from JSON and render it."""
    data_path = Path(__file__).resolve().parent / 'items.json'
    with data_path.open(encoding='utf-8') as data_file:
        data = json.load(data_file)
    return render_template('items.html', items=data.get('items', []))


if __name__ == '__main__':
    app.run(debug=True, port=5000)
