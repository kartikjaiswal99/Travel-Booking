from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.utils import timezone
from django.http import Http404
from .models import TravelOption, Booking
from .forms import BookingForm, TravelSearchForm

def home(request):
    form = TravelSearchForm(request.GET)
    travel_options = TravelOption.objects.filter(
        departure_date__gte=timezone.now().date(),
        available_seats__gt=0
    )
    
    if form.is_valid():
        source = form.cleaned_data.get('source')
        destination = form.cleaned_data.get('destination')
        travel_type = form.cleaned_data.get('travel_type')
        departure_date = form.cleaned_data.get('departure_date')
        
        if source:
            travel_options = travel_options.filter(source__icontains=source)
        if destination:
            travel_options = travel_options.filter(destination__icontains=destination)
        if travel_type:
            travel_options = travel_options.filter(travel_type=travel_type)
        if departure_date:
            travel_options = travel_options.filter(departure_date=departure_date)
    
    paginator = Paginator(travel_options, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'form': form,
        'page_obj': page_obj,
        'travel_options': page_obj.object_list
    }
    return render(request, 'travel/home.html', context)

def travel_detail(request, travel_id):
    travel_option = get_object_or_404(TravelOption, travel_id=travel_id)
    return render(request, 'travel/travel_detail.html', {'travel_option': travel_option})

@login_required
def book_travel(request, travel_id):
    travel_option = get_object_or_404(TravelOption, travel_id=travel_id)
    
    if not travel_option.is_available:
        messages.error(request, 'This travel option is not available for booking.')
        return redirect('travel:travel_detail', travel_id=travel_id)
    
    if request.method == 'POST':
        form = BookingForm(request.POST, travel_option=travel_option)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.travel_option = travel_option
            
            # Process passenger details
            passenger_names = form.cleaned_data['passenger_names']
            booking.passenger_details = {
                'passengers': [{'name': name} for name in passenger_names]
            }
            
            # Update available seats
            travel_option.available_seats -= booking.number_of_seats
            travel_option.save()
            
            booking.save()
            
            messages.success(request, f'Booking confirmed! Your booking ID is {booking.booking_id}')
            return redirect('travel:booking_detail', booking_id=booking.booking_id)
    else:
        form = BookingForm(travel_option=travel_option)
    
    context = {
        'form': form,
        'travel_option': travel_option
    }
    return render(request, 'travel/book_travel.html', context)

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    
    paginator = Paginator(bookings, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'bookings': page_obj.object_list
    }
    return render(request, 'travel/my_bookings.html', context)

@login_required
def booking_detail(request, booking_id):
    booking = get_object_or_404(Booking, booking_id=booking_id, user=request.user)
    return render(request, 'travel/booking_detail.html', {'booking': booking})

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, booking_id=booking_id, user=request.user)
    
    if booking.status == 'cancelled':
        messages.warning(request, 'This booking is already cancelled.')
        return redirect('travel:booking_detail', booking_id=booking_id)
    
    if request.method == 'POST':
        booking.cancel_booking()
        messages.success(request, 'Booking cancelled successfully!')
        return redirect('travel:booking_detail', booking_id=booking_id)
    
    return render(request, 'travel/cancel_booking.html', {'booking': booking})

def custom_404_handler(request):
    """Handle 404 errors with custom page"""
    return render(request, '404.html', status=404)
