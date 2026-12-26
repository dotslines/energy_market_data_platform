from decimal import Decimal
from django.db import models
from django.db.models import Q

from marketprices.models import MarketPrice
from utils.models import TimeStampsMixin


class Trade(TimeStampsMixin):
    """
    Price model for instrument.
    """
    marketprice = models.ForeignKey(
        MarketPrice,
        verbose_name='Market price',
        on_delete=models.PROTECT,
        related_name='prices',
    )
    amount = models.DecimalField('Total cost', default=Decimal('0'))
    quantity = models.DecimalField('Bought volume', default=Decimal('0'))
    timestamp = models.DateTimeField('Date and time that trade was made')

    class Meta:
        verbose_name = 'Trade'
        verbose_name_plural = 'Trades'
        ordering = ('timestamp', )
        indexes = (
            models.Index(
                fields=('timestamp', ),
                name='timestamp'
            ),
        )
        constraints = (
            models.CheckConstraint(
                condition=Q(amount__gte=0.0),
                name='amount_not_negative',
                violation_error_message='Amount can not be negative.'
            ),
            models.CheckConstraint(
                condition=Q(quantity__gte=0.0),
                name='quantity_not_negative',
                violation_error_message='Quantity can not be negative.'
            ),
        )

    def __str__(self):
        return f'''trade for {self.marketprice__instrument__name}: 
                {self.amount} at {self.timestamp}'''
