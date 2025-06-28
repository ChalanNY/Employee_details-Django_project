from django.contrib import admin
from projectapp.models import department
from projectapp.models import author
from projectapp.models import book

# Register your models here.
admin.site.register(department)
admin.site.register(author)
admin.site.register(book)
