# Bincom Python Developer Test

## Name
Emmanuel

## Description
This project is a Flask web application that displays and manages polling unit election results using a MySQL database.

## Features
1. View results for a selected polling unit  
2. View total results for a selected LGA (calculated from polling units)  
3. Add new polling unit results  

## Technologies Used
- Python (Flask)
- MySQL
- HTML

## How to Run
1. Clone or download the project  
2. Import the provided SQL file into MySQL  
3. Update database credentials in `app.py`  
4. Install dependencies:
pip install -r requirements.txt
5. Run the app:
python app.py
6. Open in browser:
http://127.0.0.1:5000
## Note
The LGA results are computed from polling unit results as required.