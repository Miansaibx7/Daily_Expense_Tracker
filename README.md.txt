💰 Daily Expense Tracker
A desktop GUI application built with Python and Tkinter designed to help users track their daily spending habits efficiently.
This tool allows users to input expenses, perform statistical analysis, visualize spending patterns, and save data for future reference.

🚀 Key Features
User-Friendly Interface: Clean dashboard to input expense Date, Category, and Amount.

Data Persistence: Save and load expense records using CSV files, ensuring data is never lost.

Statistical Analysis: Instantly calculate key metrics including:

Total expenditure.

Average spending per entry.

Highest single expense recorded.

Data Visualization: Integrated Matplotlib bar charts to visualize expenses by category.

Real-Time Clock: Displays current date and time on the dashboard.

🛠️ Technologies Used
Python 3.x: Core logic.

Tkinter: Graphical User Interface (GUI).

NumPy: Efficient numerical calculations (Mean, Max, Sum).

Matplotlib: Data visualization and plotting.

CSV: File handling for saving/loading data.

📦 Dependencies
To run this project, ensure you have the required libraries installed:

Bash

pip install numpy matplotlib
(Note: Tkinter is usually included with standard Python installations)

🖥️ How to Run
Clone this repository.

Install the dependencies listed above.

Run the script:

Bash

python expense_tracker.py
📸 Usage Workflow
Enter Data: Input the Date, Category (e.g., Food, Travel), and Amount.

Submit: Click "Submit" to store the entry in memory.

Analyze: Use the "Average", "Highest", or "Total" buttons to view stats.

Visualize: Click "Show Chart" to generate a bar graph of expenses by category.

Save: Click "Save/File" to export your data to a CSV file before closing.