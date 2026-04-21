# Canadian Data Dashboard

## Project Overview
This project is a Django-based web application that allows users to upload a Canadian population CSV dataset, store the data in an SQLite database, and visualize it using charts.

## Features
- Upload CSV file
- Store records in SQLite database
- Display stored data in table format
- Show three charts using Chart.js

## Technologies Used
- Python
- Django
- SQLite
- Bootstrap
- Chart.js

## Dataset Format
The CSV file must contain:
- province
- year
- population

## How to Run
1. Create virtual environment
2. Install Django
3. Run migrations
4. Start server

```bash
python -m venv venv
venv\Scripts\Activate
pip install django
python manage.py makemigrations
python manage.py migrate
python manage.py runserver