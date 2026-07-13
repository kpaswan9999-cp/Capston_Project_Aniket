# Coding Rules & Standards

## 1. Directory Structure
Strict separation must be maintained between frontend and backend code:
- `/frontend`: Contains ONLY static web assets (`.html`, `.css`, `.js`). No Python code or environment files belong here.
- `/backend`: Contains ONLY the Flask API, the ML model (`.pkl`), and Python requirements.

## 2. Frontend Guidelines
- **No Build Tools:** The frontend relies on Vanilla JS/CSS. Do not introduce Webpack, Babel, or NPM dependencies unless explicitly requested.
- **CSS Architecture:**
  - Use CSS variables (`:root`) for all theme colors, spacing, and typography to maintain a unified design system.
  - Keep styling responsive using relative units (`rem`, `em`, `vh`, `vw`) and media queries.
- **JavaScript:**
  - Use modern ES6+ syntax (`const`, `let`, arrow functions, template literals).
  - Use `async/await` for all network requests.
  - Wrap API calls in `try/catch` blocks and handle UI error states gracefully.

## 3. Backend Guidelines
- **Framework:** Flask is the standard framework.
- **Dependency Management:** All backend dependencies must be pinned to exact versions in `backend/requirements.txt` to ensure production stability (e.g., matching the exact `scikit-learn` version used to train the model).
- **Security:**
  - Ensure CORS is explicitly configured to allow the frontend origin.
  - Validate all incoming JSON payloads before processing.
- **Server:** Use `gunicorn` as the production WSGI HTTP server, never the built-in Flask development server.
