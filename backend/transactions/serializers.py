from rest_framework import serializers
from .models import Transaction

class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = [
            'id', 'title', 'amount', 'type', 'date', 'created_at',
            'is_installment', 'installment_number', 'total_installments',
            'original_transaction'
        ]

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("O valor deve ser maior que zero.")
        return value

    def validate_total_installments(self, value):
        if value < 1:
            raise serializers.ValidationError("O número de parcelas deve ser pelo menos 1.")
        if value > 24:  # Limite de 24 parcelas
            raise serializers.ValidationError("O número máximo de parcelas é 24.")
        return value