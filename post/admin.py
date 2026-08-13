from django.contrib import admin
from .models import Blog, Tag, Author, Blogdtl


admin.site.register(Blog)
admin.site.register(Tag)
admin.site.register(Author)
admin.site.register(Blogdtl)

# Register your models here.
