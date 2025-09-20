from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    path('', views.index, name='index'),
    path('admin_login/', views.admin_login, name='admin_login'),
    path('employee_login/', views.employee_login, name='employee_login'),
    path('create/', views.create, name='create'),
    path('createadmin/', views.createadmin, name='createadmin'),

    path('employee_registration/', views.employee_registration, name='employee_registration'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('employee_dashboard/', views.employee_dashboard, name='employee_dashboard'),
    path('profile/', views.profile, name='profile'),
    path('employee-events/', views.employee_events, name='employee_events'),
    path('all_employee/',views.all_employee,name='all_employee'),
    path('all_events/', views.all_events, name='all_events'),
    path('eventsrch/',views.eventsrch,name='eventsrch'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('edit_user_profile/', views.edit_user_profile, name='edit_user_profile'),
    path('employee_events/', views.employee_events, name='employee_events'),
    path('add-event/', views.add_event, name='add-event'),
    path('display_event/', views.display_event, name='display_event'),
    path('edit-event/<int:event_id>/', views.edit_event_employee, name='edit_event_employee'),
    #path('delete-event/<int:event_id>/', views.delete_employee, name='delete_employee'),
    path('delete_employee/<int:event_id>/', views.delete_employee, name='delete_employee'),
    path('employee_events1/', views.employee_events1, name='employee_events1'),
    path('all_event_chart/', views.all_event_chart, name='all_event_chart'),
    path('employee-detail/<int:employee_id>/',views.employee_detail, name='employee_detail'),


]

