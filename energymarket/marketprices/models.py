from decimal import Decimal
from django.db import models
from django.db.models import Q

from instruments.models import Instrument
from utils.models import TimeStampsMixin


class MarketPrice(TimeStampsMixin):
    """
    Price model for instrument.
    """
    instrument = models.ForeignKey(
        Instrument,
        verbose_name='Instrument',
        on_delete=models.PROTECT,
        related_name='prices',
    )
    price = models.DecimalField('Price', default=Decimal('0'))
    timestamp = models.DateTimeField('Date and time that price is for')

    class Meta:
        verbose_name = 'Price'
        verbose_name_plural = 'Prices'
        ordering = ('timestamp', )
        # automaticaly done by Django
        # indexes = (
        #     models.Index(
        #         fields=('instrument', ),
        #         name='instrument'
        #     ),
        # )
        constraints = (
            models.UniqueConstraint(
                fields=('instrument', 'price', 'timestamp'),
                name='unique_instr_price_time',
                violation_error_message='Instrument/Price/Time combination must be unique.'
            ),
            models.CheckConstraint(
                condition=Q(price__gte=0.0),
                name='price_not_negative',
                violation_error_message='Price can not be negative.'
            ),
        )

    def __str__(self):
        return f'''price for {self.instrument__name}: 
                {self.price} at {self.timestamp}'''

