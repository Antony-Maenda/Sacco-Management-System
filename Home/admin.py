from django.contrib import admin
from .models import Profile, Saving, Loan, Share, Dividend, Contact

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'national_id', 'profile_complete')
    search_fields = ('user__username', 'phone', 'national_id')


@admin.register(Saving)
class SavingAdmin(admin.ModelAdmin):
    list_display = ('member', 'amount', 'date_saved')
    list_filter = ('date_saved',)
    search_fields = ('member__user__username',)


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('member', 'amount', 'purpose', 'is_approved', 'date_requested')
    list_filter = ('is_approved',)
    search_fields = ('member__user__username', 'purpose')


@admin.register(Share)
class ShareAdmin(admin.ModelAdmin):
    list_display = ('member', 'share_units', 'date_purchased')
    list_filter = ('date_purchased',)
    search_fields = ('member__user__username',)


@admin.register(Dividend)
class DividendAdmin(admin.ModelAdmin):
    list_display = ('member', 'amount', 'date_issued')
    list_filter = ('date_issued',)
    search_fields = ('member__user__username',)

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'email')
    search_fields = ('name', 'email', 'title')