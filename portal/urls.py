from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('lost/', views.LostItemListView.as_view(), name='lost_items'),
    path('found/', views.FoundItemListView.as_view(), name='found_items'),
    path('lost/<int:pk>/', views.LostItemDetailView.as_view(), name='lost_item_detail'),
    path('found/<int:pk>/', views.FoundItemDetailView.as_view(), name='found_item_detail'),
    path('report-lost/', views.ReportLostItemView.as_view(), name='report_lost'),
    path('report-found/', views.ReportFoundItemView.as_view(), name='report_found'),
    path('search/', views.search_items, name='search_items'),
]