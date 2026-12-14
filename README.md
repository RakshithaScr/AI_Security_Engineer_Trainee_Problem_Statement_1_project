# AI Security Engineer Trainee 

## Problem Statement 1 – Assignment

### Overview
This project contains three tasks completed using Python. It covers API data retrieval, data processing, data visualization, CSV handling, and SQLite database operations.

### Task 1: API Data Retrieval and Storage

**Files:** `problem1/main.py`, `problem1/view_database.py`, `problem1/books.db`

- Fetched book details from the Open Library API.
- Retrieved book titles, author names, and publication years.
- Stored the book details in a local SQLite database.
- Checked for duplicate records before inserting.
- Retrieved and displayed the stored book information.

### Task 2: Data Processing and Visualization

**File:** `problem2/student_analysis.py`

- Fetched sample user data from the DummyJSON API.
- Processed user names and IDs.
- Generated sample marks using student IDs.
- Calculated the average marks.
- Displayed student details and average marks.
- Created a bar chart using Matplotlib.

**Assumption:** The API provides user information instead of student test scores. Therefore, sample marks were generated in Python for demonstration purposes.

### Task 3: CSV Data Import to a Database

**Files:** `problem3/csv_import.py`, `problem3/users.csv`, `problem3/users.db`

- Created a CSV file containing user details such as name, email, and city.
- Read the CSV data using Python.
- Created a SQLite database and users table.
- Inserted the CSV records into the database.
- Retrieved and displayed the stored user details.

### Technologies Used

- Python
- SQLite
- REST APIs
- Requests
- Matplotlib
- CSV

### Project Structure

problem_statement_1/

    problem1/
        main.py
        view_database.py
        books.db

    problem2/
        student_analysis.py

    problem3/
        csv_import.py
        users.csv
        users.db

    README.md

### How to Run

#### Install Required Libraries

pip install requests matplotlib

#### Run Task 1

cd problem1
python main.py

#### Run Task 2

cd problem2
python student_analysis.py

#### Run Task 3

cd problem3
python csv_import.py

**Note:** Keep the users.csv file in the same folder as csv_import.py while running Task 3. Database files are created automatically when the programs are executed.

## Problem Statement - assignment 2, assignment 3 uploaded as a docx file

### Learning Outcome

Through this assignment, I learned how to fetch data from REST APIs, process JSON responses, work with CSV files, perform SQLite database operations, calculate averages, and visualize data using Python.
