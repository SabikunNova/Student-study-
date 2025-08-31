
# from django.contrib.auth import views as auth_views
# from django.shortcuts import redirect
# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', lambda request: redirect('main/')),  # root path redirects to /main/

#     path('main/', views.main_page, name='dashboard'),
#     path('main/', views.main_page, name='main'),

#     # Authentication
#     path('login/', views.user_login, name='login'),
#     path('register/', views.user_register, name='register'),

#     # Functional pages
#     path('notes/', views.notes, name='notes'),
#     path('homework/', views.homework, name='homework'),
#     path('youtube/', views.youtube, name='youtube'),
#     path('todo/', views.todo, name='todo'),
#     path('books/', views.books, name='books'),
#     path('dictionary/', views.dictionary, name='dictionary'),
#     path('wikipedia/', views.wikipedia, name='wikipedia'),
#     path('conversion/', views.conversion, name='conversion'),

#     # ✅ Profile page
#     path('profile/', views.profile, name='profile'),
# ]

from django.contrib.auth import views as auth_views
from django.shortcuts import redirect
from django.urls import path
from . import views

urlpatterns = [
    # Root URL (Always shows login page)
    path('', views.root_view, name='root'),
    
    # Authentication
    path('login/', views.user_login, name='login'),
    path('register/', views.user_register, name='register'),
    path('logout/', views.user_logout, name='logout'),

    # Main Dashboard
    path('main/', views.main_page, name='main'),

    # Functional pages
    path('notes/', views.notes, name='notes'),
    path('homework/', views.homework, name='homework'),
    path('youtube/', views.youtube, name='youtube'),
    path('todo/', views.todo, name='todo'),
    path('todo/complete/<int:todo_id>/', views.complete_todo, name='complete_todo'),
    path('todo/delete/<int:todo_id>/', views.delete_todo, name='delete_todo'),
    path('books/', views.books, name='books'),
    path('dictionary/', views.dictionary, name='dictionary'),
    path('wikipedia/', views.wikipedia, name='wikipedia'),
    path('conversion/', views.conversion, name='conversion'),

    # Profile
    path('profile/', views.profile_view, name='profile'),

    # Reviews
    path('reviews/', views.all_reviews, name='all-reviews'),

    # Student List
    path('students/', views.student_list, name='student-list'),
]