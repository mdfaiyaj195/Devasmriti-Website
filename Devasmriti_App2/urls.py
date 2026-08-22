from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("logout/", views.logout_view, name="logout"),
    path('login/', views.send_otp_view, name='send_otp'),
    path('verify/', views.verify_otp_view, name='verify_otp'),
    path('Profile/', views.Profile_login, name='Profile_login'),
    path('details/', views.Profile_Details,  name="Details"),
    # path('Certificate_form/', views.Certificate_form,  name="Certificate_apply"),

    # for extends 
    path('index_login/', views.index_login, name="index_login"),
    path('about_login/', views.About_login, name="about_login"),
    path('contact_login/', views.Contact_login, name="contact_login"),
    path('compaigns_login/', views.Compaigns_login, name="compaigns_login"),

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)