from django.urls import path
from .views import CountryListView, SearchResultsListView, CountryDetailView
urlpatterns = [
    path('', CountryListView.as_view(), name='home'),
    path('countries/<uuid:pk>/', CountryDetailView.as_view(), name='country_detail'),
    path('search/', SearchResultsListView.as_view(), name='search_results'),
]