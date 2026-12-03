#!/usr/bin/python3
"""Fetch and process posts from JSONPlaceholder."""

import csv

import requests

POSTS_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_and_print_posts():
    """Fetch posts and print their titles on success."""
    response = requests.get(POSTS_URL)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        for post in response.json():
            print(post["title"])


def fetch_and_save_posts():
    """Fetch posts and save them to a CSV file."""
    response = requests.get(POSTS_URL)
    if response.status_code != 200:
        return

    posts = response.json()
    fields = ("id", "title", "body")
    rows = [{field: post[field] for field in fields} for post in posts]

    with open("posts.csv", "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
