import os
import django
import sys
from datetime import date

# Set up Django environment
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'payment_app.settings')
django.setup()

from api.models import Customer, Payment

def seed_data():
    print("Seeding data...")
    
    # Create customers
    customers = [
        {
            "account_number": "ACC123456",
            "issue_date": date(2023, 1, 15),
            "interest_rate": 8.5,
            "tenure": 24,
            "emi_due": 5000.00
        },
        {
            "account_number": "ACC789012",
            "issue_date": date(2023, 6, 20),
            "interest_rate": 9.0,
            "tenure": 36,
            "emi_due": 3500.50
        },
        {
            "account_number": "ACC345678",
            "issue_date": date(2024, 2, 10),
            "interest_rate": 10.2,
            "tenure": 12,
            "emi_due": 12000.00
        }
    ]

    for cust_data in customers:
        customer, created = Customer.objects.get_or_create(
            account_number=cust_data['account_number'],
            defaults=cust_data
        )
        if created:
            print(f"Created customer: {customer.account_number}")
        else:
            print(f"Customer {customer.account_number} already exists")

    print("Seeding complete.")

if __name__ == "__main__":
    seed_data()
