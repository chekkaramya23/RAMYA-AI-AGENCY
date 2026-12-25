EXAM SEAT FINDER - STREAMLIT APP
================================

FOLDER CONTENTS
---------------
app.py              Home page / portal navigation
common.py           SQLite database and shared functions
pages/admin.py      Admin login and Excel upload
pages/student.py    Student roll-number search
requirements.txt    Python dependencies

RUN ON WINDOWS
--------------
1. Install Python 3.10 or newer.
2. Open Command Prompt or VS Code terminal inside this folder.
3. Run:

   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   streamlit run app.py

4. Open the local URL shown in the terminal (usually http://localhost:8501).

ADMIN LOGIN
-----------
Default local demo password: change-me-now

CHANGE THIS BEFORE USING REAL STUDENT DATA.
You can set a custom password before starting Streamlit:

PowerShell:
   $env:ADMIN_PASSWORD="YourStrongPassword"
   streamlit run app.py

Command Prompt:
   set ADMIN_PASSWORD=YourStrongPassword
   streamlit run app.py

EXCEL FORMAT
------------
Your Excel file should have one student per row. Example headings:

Roll Number | Student Name | Room Number | Block | Exam Date | Exam Time | Exam Name | Exam Center

The admin page lets you map your own column headings. Roll Number,
Room Number and Block are required. Other fields are optional.

IMPORTANT
---------
- This is a local/demo application. The SQLite database is stored in
  exam_seats.db in this folder and is created automatically.
- Keep a backup of the original Excel file.
- Do not expose the app publicly with the default password.
- For a real college/government examination deployment, use HTTPS,
  stronger authentication, role-based access, backups and approved
  data-handling/security practices.
- The app displays only the allocation data uploaded by the admin.
