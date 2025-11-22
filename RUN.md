# How to Run the Project

This project has two components:

- **A Python FastAPI backend** (serves data)
- **A static HTML/CSS/JS frontend** (dashboard UI)

Follow the steps below.

---

## 1. Install Dependencies

Navigate into the backend folder:

```bash
cd backend
pip install -r requirements.txt
```

Make sure you have Python 3.9+ installed.

---

## 2. Start the Backend Server

From inside the `backend/` directory, run:

```bash
uvicorn main:app --reload
```

If successful, the backend will run at:

```
http://127.0.0.1:8000
```

You can test the API in your browser by visiting:

```
http://127.0.0.1:8000/summary/brad_lord
```

---

## 3. Open the Frontend

The frontend is plain HTML/CSS/JavaScript.  
No build tools are required.

Open the dashboard file:

### Mac:
```bash
open frontend/index.html
```

### Windows:
```bash
start frontend/index.html
```

Or simply double-click `index.html` in your file explorer.

---

## 4. Using the App

1. Make sure the backend is running.
2. Open the frontend in your browser.
3. Select a pitcher from the dropdown.
4. The dashboard will fetch and display the summary data.

---

## 5. Stopping the App

In the terminal running the backend, press:

```bash
CTRL + C
```

to stop the server.
