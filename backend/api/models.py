from django.db import models

class Customer(models.Model):
    account_number = models.CharField(max_length=50, unique=True, primary_key=True)
    issue_date = models.DateField()
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2)
    tenure = models.IntegerField(help_text="Tenure in months")
    emi_due = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"Account {self.account_number}"

class Payment(models.Model):
    STATUS_CHOICES = [
        ('SUCCESS', 'Success'),
        ('FAILED', 'Failed'),
        ('PENDING', 'Pending'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='payments')
    payment_date = models.DateTimeField(auto_now_add=True)
    payment_amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='SUCCESS')

    def __str__(self):
        return f"Payment of {self.payment_amount} for {self.customer.account_number}"
