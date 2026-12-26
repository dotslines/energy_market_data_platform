from django.db import models

from utils.models import TimeStampsMixin


class Instrument(TimeStampsMixin):
    """
    Energy market instrument, asset model.
    """
    name = models.CharField('Asset name', max_length=250, unique=True, db_index=True)

    class Meta:
        verbose_name = 'Instrument'
        verbose_name_plural = 'Instruments'
        ordering = ('name', )

    def __str__(self):
        return f'Instrument/Asset: {self.name}'
