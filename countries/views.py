from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Country
from django.db.models import Q

# Create your views here.
class CountryListView(ListView):
    model = Country
    template_name = 'home.html'
    context_object_name = "all_countries_list"

class CountryDetailView(DetailView):
    model = Country
    template_name = 'country_detail.html'

class SearchResultsListView(ListView):
    model = Country
    context_object_name = 'country_list'
    template_name = 'search_results.html'
    
    def get_queryset(self):
        query = self.request.GET.get('q')
        return Country.objects.filter(
            Q(name__icontains=query) | Q(continent__icontains=query)) 
    



