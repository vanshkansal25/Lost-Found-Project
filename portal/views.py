from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
from .models import LostItem, FoundItem, Category
from .forms import LostItemForm, FoundItemForm, SearchForm


def home(request):
    """Home page with recent lost and found items."""
    recent_lost = LostItem.objects.filter(status='active')[:5]
    recent_found = FoundItem.objects.filter(status='active')[:5]
    
    context = {
        'recent_lost': recent_lost,
        'recent_found': recent_found,
    }
    return render(request, 'portal/home.html', context)


class LostItemListView(ListView):
    """List view for lost items with search functionality."""
    model = LostItem
    template_name = 'portal/lost_items.html'
    context_object_name = 'items'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = LostItem.objects.filter(status='active')
        query = self.request.GET.get('q')
        category = self.request.GET.get('category')
        location = self.request.GET.get('location')
        
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query) |
                Q(additional_info__icontains=query)
            )
        
        if category:
            queryset = queryset.filter(category__id=category)
            
        if location:
            queryset = queryset.filter(location_lost__icontains=location)
            
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['search_form'] = SearchForm(self.request.GET)
        return context


class FoundItemListView(ListView):
    """List view for found items with search functionality."""
    model = FoundItem
    template_name = 'portal/found_items.html'
    context_object_name = 'items'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = FoundItem.objects.filter(status='active')
        query = self.request.GET.get('q')
        category = self.request.GET.get('category')
        location = self.request.GET.get('location')
        
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query) |
                Q(additional_info__icontains=query)
            )
        
        if category:
            queryset = queryset.filter(category__id=category)
            
        if location:
            queryset = queryset.filter(location_found__icontains=location)
            
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['search_form'] = SearchForm(self.request.GET)
        return context


class LostItemDetailView(DetailView):
    """Detail view for individual lost items."""
    model = LostItem
    template_name = 'portal/lost_item_detail.html'
    context_object_name = 'item'


class FoundItemDetailView(DetailView):
    """Detail view for individual found items."""
    model = FoundItem
    template_name = 'portal/found_item_detail.html'
    context_object_name = 'item'


class ReportLostItemView(CreateView):
    """Create view for reporting lost items."""
    model = LostItem
    form_class = LostItemForm
    template_name = 'portal/report_lost.html'
    success_url = reverse_lazy('lost_items')
    
    def form_valid(self, form):
        messages.success(self.request, 'Your lost item has been reported successfully!')
        return super().form_valid(form)


class ReportFoundItemView(CreateView):
    """Create view for reporting found items."""
    model = FoundItem
    form_class = FoundItemForm
    template_name = 'portal/report_found.html'
    success_url = reverse_lazy('found_items')
    
    def form_valid(self, form):
        messages.success(self.request, 'Your found item has been reported successfully!')
        return super().form_valid(form)


def search_items(request):
    """Combined search view for both lost and found items."""
    query = request.GET.get('q')
    category = request.GET.get('category')
    location = request.GET.get('location')
    item_type = request.GET.get('type', 'all')  # 'lost', 'found', or 'all'
    
    lost_items = []
    found_items = []
    
    if query or category or location:
        # Search lost items
        if item_type in ['lost', 'all']:
            lost_queryset = LostItem.objects.filter(status='active')
            if query:
                lost_queryset = lost_queryset.filter(
                    Q(title__icontains=query) |
                    Q(description__icontains=query) |
                    Q(additional_info__icontains=query)
                )
            if category:
                lost_queryset = lost_queryset.filter(category__id=category)
            if location:
                lost_queryset = lost_queryset.filter(location_lost__icontains=location)
            lost_items = lost_queryset[:20]
        
        # Search found items
        if item_type in ['found', 'all']:
            found_queryset = FoundItem.objects.filter(status='active')
            if query:
                found_queryset = found_queryset.filter(
                    Q(title__icontains=query) |
                    Q(description__icontains=query) |
                    Q(additional_info__icontains=query)
                )
            if category:
                found_queryset = found_queryset.filter(category__id=category)
            if location:
                found_queryset = found_queryset.filter(location_found__icontains=location)
            found_items = found_queryset[:20]
    
    context = {
        'lost_items': lost_items,
        'found_items': found_items,
        'categories': Category.objects.all(),
        'search_form': SearchForm(request.GET),
        'query': query,
        'selected_category': category,
        'selected_location': location,
        'item_type': item_type,
    }
    
    return render(request, 'portal/search_results.html', context)
