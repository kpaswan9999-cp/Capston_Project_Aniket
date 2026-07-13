# Project Memory & Context

*This file serves as a memory bank for future AI assistants or developers working on this codebase.*

## Key Decisions & Context
1. **The "Too Many Inputs" Dilemma:** 
   - *Context:* The user noted there were too many inputs on the prediction form and asked to remove some.
   - *Decision:* The machine learning model (`Logistic Regression`) was trained on 9 specific features. Removing inputs from the form would require hardcoding fallback values, which degrades the model's accuracy. 
   - *Resolution:* Instead of deleting the inputs, the UI was redesigned. The primary inputs were grouped into a clean "Incident Report", and the secondary inputs (Lighting, CCTV, Gang Related) were moved into a collapsible "Additional Context" accordion. If the user skips them, the backend gracefully handles the empty strings.

2. **Results Page Alignment Bug:**
   - *Context:* The results page originally used a flex-column layout which caused the left and right columns to have unequal heights, leaving ugly "extra space" at the bottom.
   - *Decision:* The layout was rewritten using CSS Grid (`display: grid; grid-template-columns: 1fr 1fr; align-items: stretch;`). 
   - *Resolution:* This perfectly aligns all cards in horizontal rows, permanently fixing the whitespace issue.

3. **Dependency Pinning:**
   - *Context:* The `.pkl` model was trained locally using specific versions of Scikit-Learn and Pandas.
   - *Decision:* `backend/requirements.txt` is heavily pinned (e.g., `scikit-learn==1.7.2`) to ensure that when deployed to Render, the environment exactly matches the local environment, preventing `ValueError` deserialization crashes.

## Deployment Targets
- **Frontend:** Intended for **Vercel**. Since it is pure HTML/CSS/JS, no build step is required.
- **Backend:** Intended for **Render**. Uses `gunicorn app:app` as the start command.
- **Important Gotcha:** Before deploying the frontend to Vercel, the `API_URL` variable in `frontend/static/js/main.js` MUST be updated to point to the live Render backend URL, otherwise the frontend will attempt to call `localhost:5000`.
