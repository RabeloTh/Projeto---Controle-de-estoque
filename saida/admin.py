from django.contrib import admin
from .models import Saidas


class SaidasAdmin(admin.ModelAdmin):
    list_display = [
        'produto',
        'quantidade',
        'criado',
        'modificado',
    ]


admin.site.register(Saidas, SaidasAdmin)
