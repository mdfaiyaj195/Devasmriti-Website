from . import views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('Basefile/', views.Basefile_login, name="Basefile_user"),
    path('certificate/', views.daan_certificate, name="Certificate_form"),
    path('download/', views.certificate_download, name="Download_Certificate"),

    # for views the certificate
    path("certificates/<int:pk>/", views.certificate_detail, name="certificate_detail"),
    path("certificates/<int:pk>/edit/", views.certificate_edit, name="certificate_edit"),
    path("certificates/<int:pk>/delete/", views.certificate_delete, name="certificate_delete"),
    
    # donation list
    path('donations/', views.donations_list, name="donations_list"),
    path('donations/<int:id>/edit/', views.donation_edit, name="donation_edit"),
    path('donations/<int:id>/delete/', views.donation_delete, name="donation_delete"),

    # admin login
    path('admin_login/', views.admin_login, name="admin_login"),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)