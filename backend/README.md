# Payment Collection App - Backend (Django)

## Features
- Loan details retrieval for customers.
- EMI payment processing.
- Payment history retrieval.

## Setup Instructions
1. Navigate to the `backend` directory.
2. Create a virtual environment: `python -m venv venv`.
3. Activate the virtual environment:
   - Windows: `.\venv\Scripts\activate`
   - Unix/macOS: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`. (Note: Generate this if not present)
5. Run migrations: `python manage.py migrate`.
6. (Optional) Seed data: `python seed_data.py`.
7. Run the server: `python manage.py runserver`.

## API Endpoints
- `GET /api/customers/`: List all customers and their loan details.
- `POST /api/payments/`: Create a payment.
  - Body: `{"account_number": "ACC123456", "payment_amount": 5000.00}`
- `GET /api/payments/<account_number>/`: Get payment history for a specific account.

## Database
Currently configured to use **SQLite** for local development. Can be easily switched to **MySQL** or **Postgres** in `payment_app/settings.py`.
