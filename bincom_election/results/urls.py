
# results/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Question 1
    path('polling-unit-result/', views.pu_result_page, name='pu_result_page'),
    path('ajax/wards/<int:lga_uniqueid>/', views.get_wards, name='get_wards'),
    path('ajax/polling-units/<int:ward_uniqueid>/', views.get_polling_units, name='get_polling_units'),
    path('ajax/results/<int:pu_uniqueid>/', views.get_pu_results, name='get_pu_results'),

    # Question 2
    path('lga-summary/', views.lga_summary_page, name='lga_summary_page'),

    # Question 3
    path('add-result/', views.add_pu_result_page, name='add_pu_result_page'),
    path('add-result/success/', views.add_pu_result_success, name='add_pu_result_success'),
]