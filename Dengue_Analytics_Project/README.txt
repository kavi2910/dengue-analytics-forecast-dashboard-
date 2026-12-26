PATH INTERNSHIP-STYLE LEARNING PROJECT
Project: Dengue Analytics & Forecast Dashboard

IMPORTANT
- This project uses SYNTHETIC / FAKE sample data created only for learning.
- It is NOT real patient data and must NOT be used for medical/public-health decisions.
- Forecasts are educational examples, not reliable disease predictions.

WHAT YOU NEED
1. Laptop/PC (Windows is easiest for these instructions)
2. Python 3.10 or newer
3. VS Code
4. Internet for first-time package installation

WHERE TO RUN?
- Write/edit Python code in VS Code.
- Run commands in VS Code's Terminal.
- Streamlit creates the dashboard and opens it in your web browser (Chrome/Edge).
- You do NOT need to run this in the Python IDLE window.

SETUP — WINDOWS
1. Extract the ZIP file.
2. Open VS Code.
3. Select File > Open Folder.
4. Choose the extracted folder: PATH_Dengue_Analytics_Project.
5. Open Terminal > New Terminal.
6. Create a virtual environment:
   py -m venv .venv
7. Activate it:
   .venv\Scripts\activate
   If PowerShell blocks activation, use Command Prompt terminal or run:
   .venv\Scripts\activate.bat
8. Install libraries:
   python -m pip install --upgrade pip
   pip install -r requirements.txt
9. Start the dashboard:
   streamlit run app.py
10. Browser should open automatically. If not, copy the Local URL shown in Terminal (usually http://localhost:8501) into Chrome/Edge.

HOW TO USE
- Use the left-side dropdown to choose a district.
- See monthly sample cases in the line chart.
- Compare total sample cases across districts in the bar chart.
- Check the data-quality audit table.
- See the next-month educational forecast and test RMSE/MAPE.
- Expand "View cleaned dataset" to inspect cleaned records.
- Expand "View raw data" to compare the original CSV.

FILES
app.py                 Main Streamlit dashboard
src/pipeline.py        Data cleaning, model evaluation and forecast functions
data/dengue_monthly_sample.csv  Synthetic sample dataset
requirements.txt       Python packages needed
outputs/               Folder reserved for your future reports/exports

RUN AGAIN LATER
1. Open project folder in VS Code.
2. Open Terminal.
3. Activate environment: .venv\Scripts\activate
4. Run: streamlit run app.py

COMMON PROBLEMS
- 'python' not recognized: reinstall Python and tick "Add Python to PATH"; then restart VS Code.
- 'streamlit' not recognized: activate .venv and run pip install -r requirements.txt.
- No module named ...: run pip install -r requirements.txt in the VS Code Terminal.
- Port already in use: run streamlit run app.py --server.port 8502

LEARNING ORDER
1. Open data/dengue_monthly_sample.csv in Excel and understand columns.
2. Read src/pipeline.py and understand load_and_clean().
3. Run dashboard and inspect the data audit.
4. Learn how lag_1, lag_2, lag_3 are used for forecasting.
5. Change the district dropdown and compare results.
6. Try changing sample data only after keeping a backup.

PROJECT LIMITATIONS
- Small synthetic dataset, deliberately includes a duplicate, missing value and negative value for cleaning practice.
- Median imputation is used only as a simple teaching example. Real health data needs source verification and a documented missing-data strategy.
- A random forest with lag features is a basic demonstration, not a production forecasting system.
