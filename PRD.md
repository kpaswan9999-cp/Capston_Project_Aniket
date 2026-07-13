# CrimeAI - Product Requirements Document (PRD)

## 1. Product Overview
**CrimeAI** is an advanced, AI-powered web application designed to predict the likelihood of a reported crime being resolved. By analyzing historical crime data and leveraging machine learning, it provides investigators and analysts with a statistical probability of a successful outcome based on case characteristics.

## 2. Target Audience
- **Law Enforcement Agencies:** To allocate resources effectively based on case solvability.
- **Crime Data Analysts:** To identify patterns in resolved vs. unresolved cases.
- **General Public/Researchers:** To understand statistical trends in crime resolution.

## 3. Core Features
- **Landing Page:** A sleek, modern entry point with a dynamic background, explaining the product's value proposition.
- **Prediction Form (Incident Report):** A professional, "official report" style form where users input case details (Classification, Zone Type, Weapon, etc.). Less critical inputs are progressively disclosed under an "Additional Context" accordion to keep the UI clean.
- **Results Dashboard:** A comprehensive analytical dashboard displaying:
  - The final AI verdict (Resolved vs. Unresolved).
  - Confidence metrics (Probability bars).
  - Factors aiding the investigation.
  - Factors complicating the investigation.
  - Model engine specifications.

## 4. Technical Constraints
- The backend must expose a RESTful API to handle prediction requests.
- The machine learning model (`Logistic Regression`) must remain intact with its original 9 trained features to prevent accuracy degradation.
- The application must be lightweight and deployable on free-tier cloud services (Vercel and Render).
