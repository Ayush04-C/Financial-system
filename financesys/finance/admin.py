from django.contrib import admin

from .models import FinanceUser, FinancialRecord

admin.site.register(FinanceUser)
admin.site.register(FinancialRecord)
