from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.index, name='index'),
    path('add_donate/', views.item_index, name='Add_item'),
    path("items/", views.items_list, name="items_list"),
    path('index2/', views.index2, name='index2'),
    path('items_view/', views.items_views,name="items_views"),
    path('about/', views.About, name="about"),
    path('contact/', views.Contact, name="contact"),
    path('compaigns/', views.Compaigns, name="compaigns"),
    path('donate/<int:id>/', views.donation_view, name="Donate"),
    path('debug/', views.debug_items, name="debug_items"),
    path('process_donation/<int:id>/', views.process_donation, name='process_donation'),
    path('donate_login/<int:id>/', views.Donation_login, name="donate_login"),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)