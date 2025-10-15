from django.db import models
from django.contrib.auth.models import User
from datetime import timedelta

class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ('income', 'Receita'),
        ('expense', 'Despesa'),
    ]

    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(max_length=7, choices=TRANSACTION_TYPES)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    # Campos para parcelamento
    is_installment = models.BooleanField(default=False)
    installment_number = models.IntegerField(default=1)  # Parcela atual
    total_installments = models.IntegerField(default=1)  # Total de parcelas
    original_transaction = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='installments'
    )  # Transação original para agrupar parcelas

    # Pré-configurado para autenticação futura
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    def __str__(self):
        if self.is_installment and self.total_installments > 1:
            return f"{self.title} ({self.installment_number}/{self.total_installments}) - R$ {self.amount} ({self.type})"
        return f"{self.title} - R$ {self.amount} ({self.type})"

    def save(self, *args, **kwargs):
        # Se for uma transação parcelada e for a primeira parcela, criar as demais
        if self.is_installment and self.total_installments > 1 and self.installment_number == 1 and not self.pk:
            super().save(*args, **kwargs)  # Salva a primeira parcela primeiro
            self.create_installments()
        else:
            super().save(*args, **kwargs)

    def create_installments(self):
        """Cria as parcelas subsequentes"""
        from datetime import timedelta

        for i in range(2, self.total_installments + 1):
            installment_date = self.date + timedelta(days=30 * (i - 1))  # Parcelas mensais

            Transaction.objects.create(
                title=self.title,
                amount=self.amount,
                type=self.type,
                date=installment_date,
                is_installment=True,
                installment_number=i,
                total_installments=self.total_installments,
                original_transaction=self,
                user=self.user
            )

    class Meta:
        ordering = ['-date', '-created_at']