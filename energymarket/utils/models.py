from django.db import models


class TimeStampsMixin(models.Model):
    """
    Provides time stamp fields.
    """
    created = models.DateTimeField('Created at', auto_now_add=True)
    updated = models.DateTimeField('Modified at', auto_now=True)

    class Meta:
        abstract = True
