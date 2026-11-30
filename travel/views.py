from django.shortcuts import render
from .models import Booking

def home(request):
    return render(request, 'index.html')

def destinations(request):
    return render(request, 'destinations.html')

def packages(request):
    return render(request, 'packages.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def booking(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        destination = request.POST.get('destination')
        travel_date = request.POST.get('travel_date')
        travellers = request.POST.get('travellers')
        message = request.POST.get('message')

        Booking.objects.create(
            name=name,
            email=email,
            phone=phone,
            destination=destination,
            travel_date=travel_date,
            travellers=travellers,
            message=message
        )

        return render(request, 'booking.html', {'success': True})
        
    return render(request, 'booking.html')

# Create your views here.
