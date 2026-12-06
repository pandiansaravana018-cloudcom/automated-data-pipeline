# Automated Data Pipeline

A Python-based automated data pipeline that extracts, transforms, and loads sales data into an SQLite database, generates business reports using SQL and Pandas, and creates visualizations using Matplotlib.

## Project Overview

This project demonstrates the fundamentals of Data Engineering through an end-to-end sales data pipeline.

## Features

- Extract sales data from CSV files.
- Clean and transform raw data using Python.
- Load processed data into SQLite.
- Generate sales reports using SQL and Pandas.
- Calculate total revenue and order counts.
- Analyze product-wise revenue.
- Identify best-selling products.
- Analyze customer purchases.
- Generate sales charts and dashboards using Matplotlib.

## Technologies Used

- Python
- Pandas
- SQL
- SQLite
- Matplotlib
- Git and GitHub

## Project Structure

automated-data-pipeline/
|
|-- data/
|-- database/
|-- docs/
|-- logs/
|-- reports/
|-- src/
|-- tests/
|-- main.py
|-- requirements.txt
|-- run_pipeline.bat
|-- .gitignore

## Generated Reports

- Sales Summary
- Product Revenue
- Best-Selling Product
- Customer Purchases

## Visualizations

- Product-wise Revenue Chart
- Customer Spending Chart
- Best-Selling Products Chart
- Sales Summary Dashboard

## Installation

Clone the repository:

    git clone https://github.com/pandiansaravana018-cloudcom/automated-data-pipeline.git

Navigate to the project:

    cd automated-data-pipeline

Create a virtual environment:

    python -m venv venv

Activate the environment on Windows:

    .\venv\Scripts\Activate.ps1

Install dependencies:

    pip install -r requirements.txt

## Run the Project

Run the ETL pipeline:

    python main.py

Generate sales reports:

    python src/report.py

Generate visualizations:

    python src/visualize.py

## Learning Outcomes

- Understanding ETL architecture.
- Working with CSV files.
- Data cleaning and transformation.
- SQL queries and database operations.
- Data analysis using Pandas.
- Data visualization using Matplotlib.

## Author

Data Science and AI Student

