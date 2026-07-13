# System Architecture

## Overview
CrimeAI utilizes a decoupled Client-Server architecture. This separation of concerns allows the frontend to be hosted on a fast, global CDN (Vercel) while the computationally heavier Python machine learning API is hosted on a dedicated backend server (Render).

## 1. Frontend (Client)
- **Stack:** Vanilla HTML5, CSS3, JavaScript (ES6+). No heavy frameworks (like React or Angular) to ensure lightning-fast load times and maximum simplicity.
- **Hosting:** Vercel (Static Site Deployment).
- **Functionality:**
  - `index.html`: Landing page with canvas animations.
  - `predict.html`: Collects user input via a styled form.
  - `results.html`: Displays the dashboard by reading `sessionStorage`.
  - `main.js`: Handles API requests using the native `fetch` API, manages CORS, and dynamically updates the DOM.

## 2. Backend (API Server)
- **Stack:** Python 3, Flask, Scikit-Learn, Pandas, Gunicorn.
- **Hosting:** Render (Web Service).
- **Functionality:**
  - `app.py`: Flask application that exposes the `/api/predict` endpoint.
  - **CORS:** Configured via `flask-cors` to allow requests from the Vercel domain.
  - **Model:** Loads a pre-trained `.pkl` model using `joblib`.
  - **Data Processing:** Receives JSON payloads, maps categorical string data to numerical representations using a predefined dictionary, creates a Pandas DataFrame, and feeds it to the model.
  - **Response:** Returns JSON containing the prediction, probability breakdowns, and generated risk/positive factors.

## 3. Communication Flow
1. User submits the form on `predict.html`.
2. `main.js` intercepts the submit, serializes the data, and sends a `POST` request to the Flask API.
3. Flask API processes the data, queries the ML model, and returns a JSON response.
4. `main.js` saves the JSON to `sessionStorage` and redirects the user to `results.html`.
5. `results.html` reads `sessionStorage` on load and dynamically populates the DOM to render the dashboard.
