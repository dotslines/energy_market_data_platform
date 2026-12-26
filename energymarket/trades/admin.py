from django.contrib import admin

from trades.models import Trade


@admin.register(Trade)
class TradeAdmin(admin.ModelAdmin):
    '''
    Trade representation model on administration page.
    '''
    list_display = ('timestamp', 'amount',)
    list_display_links = ('timestamp', 'amount',)
