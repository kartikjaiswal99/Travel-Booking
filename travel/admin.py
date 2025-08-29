from django.contrib import admin
from .models import TravelOption, Booking

@admin.register(TravelOption)
class TravelOptionAdmin(admin.ModelAdmin):
    list_display = ['travel_id', 'travel_type', 'source', 'destination', 
                   'departure_date', 'departure_time', 'price', 'available_seats']
    list_filter = ['travel_type', 'departure_date', 'source', 'destination']
    search_fields = ['travel_id', 'source', 'destination']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('travel_id', 'travel_type', 'source', 'destination')
        }),
        ('Schedule', {
            'fields': ('departure_date', 'departure_time', 'arrival_date', 'arrival_time')
        }),
        ('Pricing & Capacity', {
            'fields': ('price', 'total_seats', 'available_seats')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['booking_id', 'user', 'travel_option', 'number_of_seats', 
                   'total_price', 'status', 'booking_date']
    list_filter = ['status', 'booking_date', 'travel_option__travel_type']
    search_fields = ['booking_id', 'user__username', 'travel_option__travel_id']
    readonly_fields = ['booking_id', 'booking_date', 'total_price']
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('booking_id', 'user', 'travel_option', 'number_of_seats')
        }),
        ('Payment & Status', {
            'fields': ('total_price', 'status')
        }),
        ('Passenger Details', {
            'fields': ('passenger_details',)
        }),
        ('Timestamps', {
            'fields': ('booking_date',)
        })
    )
