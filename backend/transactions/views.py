from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction as db_transaction
from .models import Transaction
from .serializers import TransactionSerializer

class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer

    def get_queryset(self):
        return Transaction.objects.all()

    def perform_create(self, serializer):
        transaction_data = serializer.validated_data

        # Se for parcelada, criar a primeira parcela (as outras serão criadas automaticamente no save)
        if transaction_data.get('is_installment', False) and transaction_data.get('total_installments', 1) > 1:
            with db_transaction.atomic():
                serializer.save(installment_number=1)
        else:
            serializer.save()

    @action(detail=False, methods=['get'])
    def balance(self, request):
        """Endpoint para calcular saldo em tempo real"""
        transactions = self.get_queryset()

        total_income = sum(
            float(t.amount) for t in transactions
            if t.type == 'income'
        )
        total_expense = sum(
            float(t.amount) for t in transactions
            if t.type == 'expense'
        )

        balance = total_income - total_expense

        return Response({
            'balance': balance,
            'total_income': total_income,
            'total_expense': total_expense
        })