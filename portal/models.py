from django.db import models
from django.utils import timezone
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Categories"
        
    def __str__(self):
        return self.name


class LostItem(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('found', 'Found'),
        ('expired', 'Expired'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    location_lost = models.CharField(max_length=200, help_text="Where was this item lost?")
    date_lost = models.DateField(help_text="When was this item lost?")
    contact_name = models.CharField(max_length=100)
    contact_email = models.EmailField()
    contact_phone = models.CharField(max_length=20, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    date_posted = models.DateTimeField(default=timezone.now)
    additional_info = models.TextField(blank=True, help_text="Any additional information that might help identify the item")
    
    class Meta:
        ordering = ['-date_posted']
        
    def __str__(self):
        return f"Lost: {self.title}"
        
    def get_absolute_url(self):
        return reverse('lost_item_detail', kwargs={'pk': self.pk})


class FoundItem(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('returned', 'Returned to Owner'),
        ('expired', 'Expired'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    location_found = models.CharField(max_length=200, help_text="Where was this item found?")
    date_found = models.DateField(help_text="When was this item found?")
    contact_name = models.CharField(max_length=100)
    contact_email = models.EmailField()
    contact_phone = models.CharField(max_length=20, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    date_posted = models.DateTimeField(default=timezone.now)
    additional_info = models.TextField(blank=True, help_text="Any additional information about the found item")
    
    class Meta:
        ordering = ['-date_posted']
        
    def __str__(self):
        return f"Found: {self.title}"
        
    def get_absolute_url(self):
        return reverse('found_item_detail', kwargs={'pk': self.pk})
