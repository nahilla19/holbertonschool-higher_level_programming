#!/usr/bin/python3
"""Serve products from JSON, CSV, or SQLite using a shared template."""

import csv
import json
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, render_template, request

app = Flask(__name__)
DATA_DIR = Path(__file__).resolve().parent


def read_json_products():
    """Read products from the JSON data file."""
    with (DATA_DIR / 'products.json').open(encoding='utf-8') as data_file:
        return json.load(data_file)


def read_csv_products():
    """Read products from the CSV data file."""
    with (DATA_DIR / 'products.csv').open(encoding='utf-8',
                                          newline='') as data_file:
        return list(csv.DictReader(data_file))


def read_sql_products():
    """Read product rows from the SQLite database as dictionaries."""
    database_uri = (DATA_DIR / 'products.db').as_uri() + '?mode=ro'
    with closing(sqlite3.connect(database_uri, uri=True)) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            'SELECT id, name, category, price FROM Products'
        ).fetchall()
        return [dict(row) for row in rows]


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
    """Read the current item list and render it."""
    with (DATA_DIR / 'items.json').open(encoding='utf-8') as data_file:
        data = json.load(data_file)
    return render_template('items.html', items=data.get('items', []))


@app.route('/products')
def products():
    """Display all products, one matching ID, or an error message."""
    source = request.args.get('source')
    if source == 'json':
        product_list = read_json_products()
    elif source == 'csv':
        product_list = read_csv_products()
    elif source == 'sql':
        try:
            product_list = read_sql_products()
        except sqlite3.Error:
            return render_template('product_display.html',
                                   error='Database error')
    else:
        return render_template('product_display.html', error='Wrong source')

    product_id = request.args.get('id')
    if product_id is not None:
        try:
            requested_id = int(product_id)
            product_list = [product for product in product_list
                            if int(product['id']) == requested_id]
        except ValueError:
            product_list = []
        if not product_list:
            return render_template('product_display.html',
                                   error='Product not found')

    return render_template('product_display.html', products=product_list)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
