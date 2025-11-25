from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('Registration_Category/', views.Registration_Category, name='registration_category'),
    path('Accounts/', views.Accounts, name='accounts'),
    path('Accounts_add_user/', views.accounts_add_user, name='accounts_add_user'),
    path('Announcements/', views.Announcements, name='announcements'),
    path('Archives/', views.Archives, name='archives'),
    path('Complaints/', views.Complaints, name='complaints'),
    path('Complaints_form/', views.Complaints_form, name='complaints_form'),
    path('ID_Printing/', views.ID_Printing, name='id_printing'),
]