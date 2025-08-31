
# dashboard/admin.py

from django.contrib import admin
from .models import StudentPortal, Homework, Todo, Review, YouTubeVideo, Wikipedia

# admin.site.register(Todo)
admin.site.register(StudentPortal)
# admin.site.register(Homework)
@admin.register(Homework)
@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'is_finished')  # visible columns
    list_filter = ('is_finished', 'user')            # filter sidebar
    search_fields = ('title', 'user__username')      # admin search

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'rating', 'comment', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('user__username', 'comment')
    readonly_fields = ('created_at',)

@admin.register(YouTubeVideo)
class YouTubeVideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'added_at')
    search_fields = ('title',)

@admin.register(Wikipedia)
class WikipediaAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'added_at')
    search_fields = ('title',)
