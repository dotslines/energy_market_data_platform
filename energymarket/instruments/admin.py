from django.contrib import admin

from instruments.models import Instrument


@admin.register(Instrument)
class InstrumentAdmin(admin.ModelAdmin):
    '''
    Instrument representation model on administration page.
    '''
    list_display = ('id', 'name', )
    list_display_links = ('id', 'name', )
