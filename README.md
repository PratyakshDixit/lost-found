Lost and Found Management System
A Python command-line project for recording lost and found items and tracking them from the initial report to return. It uses pandas to search, sort, and update records stored in CSV files.
Getting started
1. Install Python 3 and open a terminal in the project folder.
2. If your downloaded filenames end in (2), remove that suffix. Keep the Python script and both CSV files in the same folder.
   LostAndFound_Milestone.py
   L&F.csv
3. Install pandas. Install Matplotlib if you want to use the chart option.
   python -m pip install pandas
   python -m pip install matplotlib
4. Run the script from the same folder.
   python LostAndFound_Milestone.py
   At the login prompt, use the demo user ID and password configured near the top of the script.
Menu
Option	Action
1	Add a lost or found report with a unique record ID.
2	Remove a record by ID after confirming the deletion.
3	Update an existing record, including its status or report date.
4	Search for records by a selected field.
5	Sort records in ascending or descending order.
6	Display all records, compare original and current counts by report type and status, or chart current lost and found counts.
7	Filter records by status.
8	Exit the program.


Reports include an item description, identifying features, category, location, report date, and reporter contact details. Enter dates in DD-MM-YYYY format. Available statuses are Reported, Under review, Waiting for owner, Claimed, and Returned.
How the data is stored
- L&F.csv holds the original records used for comparison in the summary report.
- The program saves additions, edits, and deletions to its working CSV file.
Before pushing to a public repository, replace any real names and email addresses in the CSVs with sample data. The script uses a hardcoded demo login, so use sample credentials there as well.
