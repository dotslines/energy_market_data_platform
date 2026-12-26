from django.contrib import admin

from marketprices.models import MarketPrice


@admin.register(MarketPrice)
class MarketPriceAdmin(admin.ModelAdmin):
    '''
    MarketPrice representation model on administration page.
    '''
    list_display = ('timestamp', 'instrument', 'price')
