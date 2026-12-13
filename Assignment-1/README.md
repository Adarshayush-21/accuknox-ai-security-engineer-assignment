# Assignment 1: Python and Database Programming

## Problem 1: API Data Retrieval and Storage

**Objective:** Fetch book information from an external REST API and
store it in SQLite.

Implementation:
- Used Open Library REST API.
- Retrieved book titles, authors and publication years.
- Created a SQLite database.
- Inserted API records using parameterized SQL queries.
- Retrieved and displayed stored records.

File: `api_sqlite_books.py`

## Problem 2: Data Processing and Visualization

**Objective:** Calculate average student scores and visualize
the results using a bar chart.

Implementation:
- Retrieved student information through REST API.
- Processed student scores.
- Calculated average score.
- Created a bar chart using Matplotlib.

Note: The demonstration currently uses illustrative scores
because the selected API does not provide test scores.

File: `student_scores_visualization.py`

## Problem 3: CSV Data Import

**Objective:** Import user information from CSV into SQLite.

Implementation:
- Read CSV using Python csv module.
- Created SQLite users table.
- Inserted user records.
- Used email uniqueness to prevent duplicates.

File: `csv_to_sqlite.py`

## Technologies

- Python
- SQLite
- REST API
- Requests
- Matplotlib
- CSV