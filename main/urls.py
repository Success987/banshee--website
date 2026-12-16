
from django.urls import path
from . import views
from .views import robots_txt

urlpatterns = [

    # Home Page
    path('', views.home, name='home'),
    path('robots.txt', robots_txt, name='robots_txt'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Inquiry
    path('dashboard/inquiry/add/', views.add_inquiry, name='add_inquiry'),

    path('dashboard/inquiry/view/<int:id>/', views.view_inquiry, name='view_inquiry'),

    path('dashboard/inquiry/edit/<int:id>/', views.edit_inquiry, name='edit_inquiry'),

    path('dashboard/inquiry/delete/<int:id>/', views.delete_inquiry, name='delete_inquiry'),

    # Projects
    path('dashboard/projects/', views.project_list, name='project_list'),

    path('dashboard/projects/add/', views.add_project, name='add_project'),

    path('dashboard/projects/view/<int:id>/', views.view_project, name='view_project'),

    path('dashboard/projects/edit/<int:id>/', views.edit_project, name='edit_project'),

    path('dashboard/projects/delete/<int:id>/', views.delete_project, name='delete_project'),

    # Tasks
    path('dashboard/tasks/', views.task_list, name='task_list'),

    path('dashboard/tasks/add/', views.add_task, name='add_task'),

    path('dashboard/tasks/edit/<int:id>/', views.edit_task, name='edit_task'),

    path('dashboard/tasks/delete/<int:id>/', views.delete_task, name='delete_task'),

    path('dashboard/tasks/view/<int:id>/', views.view_task, name='view_task'),

]
