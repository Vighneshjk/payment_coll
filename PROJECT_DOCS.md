# Payment Collection App Documentation

## Overview
This application allows customers with personal loans to view their loan details and make EMI payments.

## Tech Stack
- **Frontend**: React Native (Expo)
- **Backend**: Django (Django REST Framework)
- **Database**: SQLite (Local Dev) / MySQL/Postgres (Production)

---

## Local Setup

### Backend Setup
1. Navigate to the `backend` folder: `cd backend`
2. Create and activate a virtual environment:
   - `python -m venv venv`
   - `.\venv\Scripts\activate` (Windows)
3. Install dependencies: `pip install -r requirements.txt`
4. Run migrations: `python manage.py migrate`
5. (Optional) Seed test data: `python seed_data.py`
6. Start the server: `python manage.py runserver`

### Frontend Setup
1. Navigate to the `frontend` folder: `cd frontend`
2. Install dependencies: `npm install`
3. Configure API URL in `.env`: `EXPO_PUBLIC_API_URL=http://localhost:8000/api`
4. Start the app: `npx expo start`
5. Press `w` to open in browser (web) or use the Expo Go app.

---

## API Endpoints
- `GET /api/customers/`: Fetch all loans.
- `POST /api/payments/`: Create a payment.
- `GET /api/payments/<account_number>/`: View payment history.

---

## CI/CD Pipeline Configuration
The project is ready for CI/CD setup with GitHub Actions.
1. **Frontend**: Use `expo-cli` for building the APK/IPA and Vercel/Netlify for the web version.
2. **Backend**: Dockerize the Django application and deploy to AWS EC2 using GitHub Actions.
3. Use environment variables for sensitive data like `DB_PASSWORD` and `SECRET_KEY`.

---

## Deployment on AWS EC2
1. Launch an EC2 instance (Ubuntu recommended).
2. Install Docker and Docker Compose.
3. Clone the repositories.
4. Set up Nginx as a reverse proxy.
5. Secure with SSL using Certbot.
