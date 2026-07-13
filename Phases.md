# Development Phases

## Phase 1: MVP & Core Functionality (COMPLETED)
- Extract ML logic from Jupyter Notebooks into a production-ready Flask REST API.
- Establish the backend structure and `requirements.txt`.
- Develop a modern, responsive frontend (Landing, Predict, Results).
- Integrate frontend and backend via REST.
- Refine the UI/UX (Official Report layout, CSS Grid Results Dashboard).
- Prepare deployment guides for Vercel and Render.

## Phase 2: Analytics & Database Storage (PLANNED)
- Integrate a PostgreSQL database via SQLAlchemy on the backend.
- Save every user query and prediction result to the database.
- Create an Admin Dashboard to view historical predictions and model accuracy drift over time.
- Implement user authentication (JWT) to allow investigators to save cases to their profiles.

## Phase 3: Advanced Visualizations (PLANNED)
- Add interactive geographic mapping (e.g., Leaflet.js or Mapbox) to visually plot high-risk crime zones.
- Add dynamic charting (Chart.js) on the results page to compare the current case against historical averages.

## Phase 4: CI/CD Pipeline (PLANNED)
- Set up GitHub Actions to automatically run unit tests on the Flask API on every pull request.
- Automate the deployment pipeline so that pushes to the `main` branch automatically deploy to Render and Vercel.
