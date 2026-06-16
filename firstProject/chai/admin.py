from django.contrib import admin
from .models import mymodel,chaiReview, Certificate, Stores
# Register your models here.

class ChaiReviewInline(admin.TabularInline):
    model = chaiReview
    extra = 2 

class CertificateAdmin(admin.ModelAdmin):
    list_display = ('chai', 'Certificate_no', 'issued_date')

class mymodelAdmin(admin.ModelAdmin):
    list_display = ('name' , 'type' ,'date_added')  
    inlines = [ChaiReviewInline]


class StoresAdmin(admin.ModelAdmin):
    list_display = ('name' , 'location')
    filter_horizontal = ('chai_varities',)

admin.site.register(mymodel, mymodelAdmin)  
admin.site.register(Certificate, CertificateAdmin)
admin.site.register(Stores, StoresAdmin) 