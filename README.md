#  Washington Nationals Pitch Dashboard  
A full-stack web application that visualizes MLB pitcher performance using real pitch-tracking data.  
The app includes a FastAPI backend, a SQLite database, and a modern HTML/CSS/JS frontend.

##  Project Overview

The Washington Nationals Pitch Dashboard allows users to select an MLB pitcher and instantly view a detailed breakdown of:

- Pitch usage percentage  
- Average release speed  
- Horizontal & vertical movement  
- Spin rate  
- Batted-ball metrics (exit velocity, launch angle, etc.)  

The dashboard is styled with a modern "glass-UI" aesthetic and Nationals-themed colors.

##  Features

-  **FastAPI backend** serving live JSON summaries  
-  **SQLite database** (`pitches.db`) containing real MLB data  
-  **Modern glass-UI frontend** with animations  
-  **Pitcher dropdown** with 10 MLB pitchers  
-  **Dynamic table rendering**  
-  **About page**  
-  **Fully asynchronous data fetching**  
-  **Testable API endpoint** (`/summary/{pitcher_key}`)

##  Demo Flow

1. User selects a pitcher.  
2. Frontend sends a GET request using `fetch()`.  
3. FastAPI backend queries SQLite.  
4. Aggregated statistics returned as JSON.  
5. Frontend renders an animated summary table.  

##  Folder Structure

```
Nats_Pitcher_Stats/
├── backend/
│   ├── main.py
│   ├── db.py
│   ├── pitches.db
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── about.html
│   ├── script.js
│   ├── nats_logo.png
│   └── styles.css
├── screenshots/
├── project_writeup.pdf
├── RUN.md
└── .git/
```

##  Technologies Used

### Frontend
- HTML  
- CSS  
- Vanilla JavaScript (Fetch API)

### Backend
- Python  
- FastAPI  
- Uvicorn  

### Database
- SQLite (`pitches.db`)

##  How to Run the Project

See **RUN.md** for detailed instructions.

##  API Endpoints

### GET /summary/{pitcher_key}

Returns pitcher summary JSON.

Example:

```
http://127.0.0.1:8000/summary/brad_lord
```

##  Screenshots

Placed required screenshots in `/screenshots`.

##  Assignment Write-Up

The required 1–2 page PDF is included as:

```
project_writeup.pdf
```

##  Credits

Developed as part of the Software Engineering Intern Web Development Assignment.
# Nats_TakeHome
