from django import forms
from django.utils import timezone
from datetime import date
from .models import LostItem, FoundItem, Category


class LostItemForm(forms.ModelForm):
    class Meta:
        model = LostItem
        fields = [
            'title', 'description', 'category', 'location_lost', 
            'date_lost', 'contact_name', 'contact_email', 
            'contact_phone', 'additional_info'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter a brief title for your lost item'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe your lost item in detail'
            }),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'location_lost': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Where did you lose this item?'
            }),
            'date_lost': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'contact_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your full name'
            }),
            'contact_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your email address'
            }),
            'contact_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your phone number (optional)'
            }),
            'additional_info': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Any additional information that might help identify your item'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set max date to today
        self.fields['date_lost'].widget.attrs['max'] = date.today().isoformat()


class FoundItemForm(forms.ModelForm):
    class Meta:
        model = FoundItem
        fields = [
            'title', 'description', 'category', 'location_found', 
            'date_found', 'contact_name', 'contact_email', 
            'contact_phone', 'additional_info'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter a brief title for the found item'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe the found item in detail'
            }),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'location_found': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Where did you find this item?'
            }),
            'date_found': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'contact_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your full name'
            }),
            'contact_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your email address'
            }),
            'contact_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your phone number (optional)'
            }),
            'additional_info': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Any additional information about the found item'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set max date to today
        self.fields['date_found'].widget.attrs['max'] = date.today().isoformat()


class SearchForm(forms.Form):
    q = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search items...',
            'name': 'q'
        }),
        label='Search'
    )
    
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label="All Categories",
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Category'
    )
    
    location = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Location...',
        }),
        label='Location'
    )
    
    type = forms.ChoiceField(
        choices=[
            ('all', 'All Items'),
            ('lost', 'Lost Items Only'),
            ('found', 'Found Items Only'),
        ],
        required=False,
        initial='all',
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Item Type'
    )