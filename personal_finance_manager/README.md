Complete Python Personal Finance Manager

1. Project Overview

The Complete Python Personal Finance Manager is a command line based application developed using Python.
The purpose of this project is to help users track daily expenses, store financial records, generate reports, analyze spending patterns, visualize expenses using charts, and maintain backup of data.

This project demonstrates object oriented programming, file handling with CSV, modular code structure, input validation, error handling, and data visualization.

2. Objectives

The main objectives of this project are:

Track and manage personal expenses efficiently
Store expense data permanently using CSV files
Generate total, average, and category wise reports
Provide monthly spending analysis
Display charts for visualization of expenses
Implement backup and restore functionality
Create a simple and user friendly command line interface

3. Features Implemented

Core features:

Expense class with attributes amount, category, date, and description
CSV based data storage
Input validation and error handling
Interactive command line menu system
View all saved expenses

Reporting and analysis:

Total expense calculation
Average expense calculation
Category wise summary
Monthly report generation

Advanced features:

Expense visualization using matplotlib charts
Data backup and restore functionality
Modular code organization
Basic unit testing for report functions

4. Project Structure

personal_finance_manager/

main.py
requirements.txt
README.md

src/
expense.py
file_manager.py
menu.py
reports.py
charts.py
utils.py

data/
expenses.csv

docs/
user_guide.md

tests/
test_basic.py

screenshots/

5. Technologies Used

Python 3
CSV module for file handling
Matplotlib for charts and visualization
Object oriented programming concepts
Command line interface

6. Setup and Installation

Step 1 clone the repository

git clone <your github repo link>
cd personal_finance_manager

Step 2 install dependencies

pip install -r requirements.txt

Step 3 run the application

python main.py

7. Working of the System

The user selects an option from the main menu.
Expense details are validated before saving.
Data is stored in a CSV file for persistence.
Reports and summaries are calculated automatically from stored data.
Charts visualize category wise spending patterns.
Backup and restore features ensure data safety.

8. Screenshots

Screenshots of the working application are stored in the screenshots folder.
These include main menu, add expense screen, view expenses, reports output, chart visualization, and backup restore operations.

9. Technical Explanation

Object oriented design is used to represent each expense as an object.
CSV files are used for lightweight and simple persistent storage.
The project follows a modular architecture by separating logic into multiple files such as expense, file manager, reports, charts, utilities, and menu.
Matplotlib library is used to generate visual charts for expense analysis.

10. Testing Evidence

Basic unit testing is provided in the file tests/test_basic.py.
This verifies total expense calculation, average expense calculation, and correctness of category wise summary.

11. Troubleshooting

If the CSV file is not found, ensure the data folder exists or run the program once to create it automatically.
If the chart is not displayed, install matplotlib using pip install matplotlib.
If invalid input errors occur, enter a positive numeric amount and date in YYYY MM DD format.

12. Future Improvements

Budget planning and spending alerts
Prediction of future expenses
Graphical user interface or mobile application
Cloud based data synchronization
Advanced analytics dashboard

13. Conclusion

The Complete Python Personal Finance Manager demonstrates practical implementation of Python programming concepts through a real world expense tracking system.
It includes modular architecture, persistent storage, reporting, visualization, and data safety features.
The project satisfies academic requirements and serves as a strong beginner to intermediate level Python application.

14. Author

Sneha
Complete Python Personal Finance Manager Project

