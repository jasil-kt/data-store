
from django.urls import path

from data_app import views
from data_app.views import fetch_page, store_page, store_data, fetch_data

urlpatterns = [
    path('', store_page, name='store-page'),
    path('fetch/', fetch_page, name='fetch-page'),
    path('store/', store_data, name='store-data'),
    path('get/', fetch_data, name='fetch-data'),
]