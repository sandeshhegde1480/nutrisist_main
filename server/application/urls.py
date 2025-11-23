from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_page, name='login'),
    path('', views.homepage, name='home'),
    path('logout/', views.logout_page, name='logout'),
    path('profile/',views.profile, name='profile'),
    path('edit-profile/',views.edit_profile, name='edit-profile'),
    path('diet-plan/', views.plan_diet, name='diet_plan'),
    path('delete-account/', views.delete_account, name='delete-account'),
    path('google-fit/auth/', views.google_fit_auth, name='google_fit_auth'),
    path('google-fit/callback/', views.google_fit_callback, name='google_fit_callback'),
    path('reports/', views.report, name='reports'),
    path('complete-profile/', views.factors, name = 'complete-profile'),
    path('about-us/', views.about_page, name = 'about-us'),
    path('contact-us/', views.contact, name = 'contact-us'),
    path('reflect/', views.reflect, name = 'reflect'),
]