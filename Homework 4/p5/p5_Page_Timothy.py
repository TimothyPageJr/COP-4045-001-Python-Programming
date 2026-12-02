"""A small Flask comment board for COP 4045 Homework 4, Problem 5."""

import csv
import os
import re
import secrets
from datetime import datetime
from pathlib import Path

from flask import Flask, redirect, render_template, request, session, url_for


app = Flask(__name__)
# Set FLASK_SECRET_KEY in the environment to keep sessions valid across restarts.
app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)

COMMENTS_FILE = Path(__file__).with_name("comments.csv")
CSV_FIELDS = ["author", "date", "time", "comment", "hashtags"]


def ensure_comments_file():
    """Create the local CSV file with its column names if it does not exist."""
    if not COMMENTS_FILE.exists() or COMMENTS_FILE.stat().st_size == 0:
        with COMMENTS_FILE.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=CSV_FIELDS)
            writer.writeheader()


def load_comments():
    """Read all saved comments from the local CSV file."""
    ensure_comments_file()
    with COMMENTS_FILE.open("r", newline="", encoding="utf-8") as csv_file:
        return list(csv.DictReader(csv_file))


def save_comment(author, comment, hashtags):
    """Append one comment, with its author and local date and time, to the CSV."""
    ensure_comments_file()
    now = datetime.now()
    comment_row = {
        "author": author,
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%I:%M:%S %p"),
        "comment": comment,
        "hashtags": hashtags,
    }

    with COMMENTS_FILE.open("a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=CSV_FIELDS)
        writer.writerow(comment_row)


def format_hashtags(raw_hashtags):
    """Add a # to each comma- or space-separated hashtag."""
    tags = re.split(r"[\s,]+", raw_hashtags.strip())
    return " ".join("#" + tag.lstrip("#") for tag in tags if tag.lstrip("#"))


def find_comments(author_query, words_query, hashtag_query):
    """Return comments that match every search field the user filled in."""
    comments = load_comments()
    author_query = author_query.casefold()
    words_query = words_query.casefold()
    hashtag_query = hashtag_query.casefold()

    return [
        comment
        for comment in comments
        if (not author_query or author_query in comment["author"].casefold())
        and (not words_query or words_query in comment["comment"].casefold())
        and (not hashtag_query or hashtag_query in comment["hashtags"].casefold())
    ]


@app.route("/", methods=["GET", "POST"])
def index():
    """Show the comment form and all comments, or save a submitted comment."""
    error = ""
    draft_comment = ""
    draft_hashtags = ""

    if request.method == "POST":
        submitted_username = request.form.get("username", "").strip()
        username = submitted_username or session.get("username", "")
        draft_comment = request.form.get("comment", "").strip()
        draft_hashtags = request.form.get("hashtags", "").strip()

        if not username:
            error = "Enter a username before submitting a comment."
        elif not draft_comment:
            error = "Write a comment before submitting."
        else:
            session["username"] = username
            save_comment(username, draft_comment, format_hashtags(draft_hashtags))
            return redirect(url_for("index"))

    return render_template(
        "index.html",
        comments=load_comments(),
        username=session.get("username", ""),
        error=error,
        draft_comment=draft_comment,
        draft_hashtags=draft_hashtags,
    )


@app.route("/search")
def search():
    """Show comments matching the author's name, comment words, and hashtags."""
    author_query = request.args.get("author", "").strip()
    words_query = request.args.get("words", "").strip()
    hashtag_query = request.args.get("hashtags", "").strip()

    return render_template(
        "search.html",
        comments=find_comments(author_query, words_query, hashtag_query),
        author_query=author_query,
        words_query=words_query,
        hashtag_query=hashtag_query,
    )


if __name__ == "__main__":
    # Start Flask's local development server at http://127.0.0.1:5000.
    app.run()
