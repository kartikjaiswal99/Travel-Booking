from django.shortcuts import render
from django.http import HttpResponseNotFound, HttpResponseServerError
import re

def custom_404_view(request, exception=None):
    """Custom 404 error page with context-aware messages"""
    
    # Get the requested path
    requested_path = request.path
    
    # Provide contextual error messages based on the URL
    context = {
        'requested_path': requested_path,
        'error_type': 'general'
    }
    
    # Check for common travel-related URL patterns
    if '/travel/' in requested_path:
        context['error_type'] = 'travel'
        context['suggestion'] = 'The travel option you\'re looking for might not exist or has been removed.'
    elif '/booking/' in requested_path:
        context['error_type'] = 'booking'
        context['suggestion'] = 'The booking ID you\'re looking for might be incorrect or has been cancelled.'
    elif '/accounts/' in requested_path:
        context['error_type'] = 'account'
        context['suggestion'] = 'The account page you\'re looking for might not exist.'
    else:
        context['suggestion'] = 'The page you\'re looking for might have been moved or doesn\'t exist.'
    
    return render(request, '404.html', context, status=404)
