from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from todo_app import views as todo_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', todo_views.index, name='index'),  # Rute untuk tampilan daftar tugas
    path('delete/<int:task_id>/', todo_views.delete_task, name='delete_task'),
    path('edit/<int:task_id>/', todo_views.edit_task, name='edit_task'),
    path('login/', todo_views.custom_login, name='login'),
    path('logout/', todo_views.logout_view, name='logout'),
    path('register/', todo_views.register, name='register'),  # Rute untuk registrasi
    path('delete-account/', todo_views.delete_account, name='delete_account'),
]