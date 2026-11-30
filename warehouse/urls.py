from django.urls import path
from .views import WarehouseLocationListView,LoadPalletView,UnloadPalletView,ShuttleListView,OccupancyHistoryListView

urlpatterns = [
    path( 'locations/', WarehouseLocationListView.as_view(), name ='warehouse-locations'),
    path('load/',LoadPalletView.as_view(),name='load-pallet'),
    path('unload/',UnloadPalletView.as_view(),name='unload-pallet'),
    path('shuttles/',ShuttleListView.as_view(), name='shuttle-list'),
    path('occupancy-history/',OccupancyHistoryListView.as_view(),name='occupancy-history'),
]
