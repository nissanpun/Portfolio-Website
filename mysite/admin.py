from django.contrib import admin
from .models import MyDetails
from .models import Qualification, Experience, Certification

# Register your models here.
admin.site.register(MyDetails)
admin.site.register(Qualification)
admin.site.register(Experience)
admin.site.register(Certification)

