COLLEGE MANAGEMENT & ANALYTICS DASHBOARD
========================================

Project structure
-----------------
app.py          Main application, login gate and sidebar navigation
sales.py        Sales CSV upload, filters, metrics, table and charts
profile.py      Student profile form and saved profile display
feedback.py     Feedback form, stored submissions and average ratings
images.py       Multiple image upload and gallery with file details
sales.csv       Sample dataset used by Sales Analysis
requirements.txt Python package dependencies

Run on Windows
--------------
1. Extract the ZIP file.
2. Open Command Prompt or terminal in the extracted project folder.
3. (Recommended) Create and activate a virtual environment:
      python -m venv venv
      venv\Scripts\activate
4. Install dependencies:
      pip install -r requirements.txt
5. Start the app:
      streamlit run app.py
6. Open the local address shown in the terminal (usually http://localhost:8501).

Demo login credentials
----------------------
USN: 1CS101    Password: 1234
USN: 1CS102    Password: 4321

Important
---------
These are classroom/demo credentials adapted from the supplied login example.
They are not secure production authentication. Data stored in st.session_state
is temporary and normally lasts only for the current browser session. For
persistent storage or real deployment, use a database and proper authentication.

CSV format
----------
Your uploaded sales CSV must contain these exact column names:
Product, Category, Region, Units, Sales
