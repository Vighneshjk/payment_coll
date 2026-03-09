from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import generics
from .models import Customer, Payment
from .serializers import CustomerSerializer, PaymentSerializer

class CustomerListView(generics.ListAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

class PaymentCreateView(APIView):
    def post(self, request):
        account_number = request.data.get('account_number')
        payment_amount = request.data.get('payment_amount')
        
        try:
            customer = Customer.objects.get(account_number=account_number)
            payment = Payment.objects.create(
                customer=customer,
                payment_amount=payment_amount,
                status='SUCCESS'
            )
            serializer = PaymentSerializer(payment)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Customer.DoesNotExist:
            return Response({"error": "Customer not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

class PaymentHistoryView(APIView):
    def get(self, request, account_number):
        try:
            customer = Customer.objects.get(account_number=account_number)
            payments = Payment.objects.filter(customer=customer)
            serializer = PaymentSerializer(payments, many=True)
            return Response(serializer.data)
        except Customer.DoesNotExist:
            return Response({"error": "Customer not found"}, status=status.HTTP_404_NOT_FOUND)
