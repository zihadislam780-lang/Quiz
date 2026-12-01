from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Quiz)
admin.site.register(Question)
admin.site.register(Option)
admin.site.register(Participant)
admin.site.register(Result)