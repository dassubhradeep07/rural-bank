@echo off
cd frontend
set BACKEND_URL=http://127.0.0.1:5000
"C:\Program Files\Python313\python.exe" -m streamlit run streamlit_app.py --server.address 127.0.0.1 --server.port 8501
