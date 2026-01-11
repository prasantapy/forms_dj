from django.contrib import admin
from core.models import user_details

@admin.register(user_details)
class admin_model(admin.ModelAdmin):
        
        list_display=['id','name','age','email']