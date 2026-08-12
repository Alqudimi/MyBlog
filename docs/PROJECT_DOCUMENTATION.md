# Project documentation

## Overview

MyBlog is a Python web application with `app.py`, database initialization code, data models, templates, and static assets. The `.env.example` file indicates environment-based configuration.

## Development

Create a virtual environment, install the dependencies from `requirements.txt`, configure the local environment from `.env.example`, initialize the database with `init_db.py` when appropriate, and run `app.py`.

## Content and security

Use parameterized database access, sanitize rendered content, protect administrative actions, configure secure cookies, and keep the local database and secrets out of version control.
