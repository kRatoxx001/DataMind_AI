DataMind AI — Setup Guide
=========================

FOLDER STRUCTURE
----------------
datamind-ai/
├── start_datamind.bat        <- Double-click to start everything
├── autostart_setup.bat       <- Run ONCE to auto-start on Windows login
├── datamind-ai.html          <- Open this in Chrome (your website)
├── sample-data/
│   └── dirty_sales_data.csv  <- Test file to try the platform
└── backend/
    ├── main.py
    ├── models.py
    ├── ai_routes.py
    ├── cleaning.py
    ├── charts.py
    ├── requirements.txt
    └── .env                  <- Paste your GROQ_API_KEY here

FIRST TIME SETUP (do this once)
---------------------------------
1. Install Ollama from https://ollama.com
2. Open Command Prompt and run: ollama run llama3.2:1b
3. Run autostart_setup.bat as Administrator (right-click)
4. In backend folder: pip install -r requirements.txt

DAILY USE
----------
1. Double-click start_datamind.bat
2. Open datamind-ai.html in Chrome
3. Upload dirty_sales_data.csv to test

FOR DEPLOYMENT (users don't need Ollama)
------------------------------------------
1. Get free key at https://console.groq.com
2. Open backend/.env and add: GROQ_API_KEY=gsk_your_key_here
3. Deploy backend to any server (Railway, Render, DigitalOcean)
4. Users visit your site — AI works instantly for them

BACKEND API DOCS
-----------------
When backend is running: http://localhost:8000/api/docs
