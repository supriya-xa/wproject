from django.contrib import admin
from .models import Category, WeatherPost
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    list_display_links = ('id', 'title')

class WeatherPostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    list_display_links = ('id', 'title')
admin.site.register(Category,CategoryAdmin)
admin.site.register(WeatherPost, WeatherPostAdmin)

    