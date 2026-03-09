from django.urls import path
from .views import CustomerListView, PaymentCreateView, PaymentHistoryView

urlpatterns = [
    path('customers/', CustomerListView.as_view(), name='customer-list'),
    path('payments/', PaymentCreateView.as_view(), name='payment-create'),
    path('payments/<str:account_number>/', PaymentHistoryView.as_view(), name='payment-history'),
]
