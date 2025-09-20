from django.shortcuts import render,redirect
from django.contrib import auth
from django.contrib import messages 
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import AdminProfile, EmployeeProfile,Event

# Views for Authentication and User Registration

def index(request):
    return render(request, 'index.html')


from django.contrib import messages
from django.shortcuts import render, redirect
from .models import AdminProfile

def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check if a person with the given username and password exists
        try:
            admin_person = AdminProfile.objects.get(username=username, password=password)
            return render(request, 'admin_dashboard.html', {'admin_person': admin_person})
        except AdminProfile.DoesNotExist:
            messages.error(request, 'Invalid username or password. Please try again.')

    return render(request, 'admin_login.html')

def create(request):
        return render(request, 'admin_create.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import AdminProfile  # Import the AdminProfile model

def createadmin(request):
    if request.method == 'POST':
        admin_name = request.POST.get('name')  # Make sure the field name matches your HTML form
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check if the username already exists
        if AdminProfile.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists. Please choose another.')
        else:
            # Create a new AdminProfile instance
            admin_profile = AdminProfile(
                admin_name=admin_name,
                username=username,
                password=password,
            )
            admin_profile.save()
            messages.success(request, 'Admin account created successfully.')

    return render(request, 'admin_create.html')


    

from django.shortcuts import render
from django.contrib import messages
from .models import EmployeeProfile

def employee_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Check if a person with the given username and password exists
        try:
            employee_person = EmployeeProfile.objects.get(username=username, password=password)
            employee_id = employee_person.employee_id
            employee_name = employee_person.employee_name
            request.session['employee_id'] = employee_id# Set the value in the session
            request.session['employee_name'] = employee_name  # Set the value in the session
            context = {
                'employee_person': employee_person,
                'employee_id': employee_id
            }
            return render(request, 'employee_dashboard.html', context)
        except EmployeeProfile.DoesNotExist:
            messages.error(request, 'Invalid username or password. Please try again.')

    return render(request, 'employee_login.html')



def employee_dashboard(request):
    return render(request, 'employee_dashboard.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import EmployeeProfile  # Import the EmployeeProfile model

def employee_registration(request):
    if request.method == 'POST':
        employee_id = request.POST['employee_id']
        employee_name = request.POST['employee_name']
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password == confirm_password:
            # Check if the username or email already exists
            if EmployeeProfile.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists. Please choose another.')
            else:
                # Create a new EmployeeProfile instance
                employee_profile = EmployeeProfile(
                    employee_id=employee_id,
                    employee_name=employee_name,
                    username=username,
                    password=password
                )
                employee_profile.save()
                messages.success(request, 'Registered successfully. You can now log in.')
        else:
            messages.error(request, 'Passwords do not match. Please try again.')

    return render(request, 'employee_registration.html')




from django.core.exceptions import ObjectDoesNotExist


@login_required
def employee_events(request):
    # Get the employee_id from the session
    employee_id = request.session.get('employee_id')
    
    # Query events that belong to the employee with the given employee_id
    events = Event.objects.filter(employee_id=employee_id)
    
    return render(request, 'employee_events.html', {'events': events})

from django.db.models import Q

def employee_events1(request):
    query = request.GET.get('q', '')
    
    # Filter events based on search query
    events = Event.objects.filter(
        (Q(event_name__icontains=query) |
         Q(date__icontains=query) |
         Q(event_type__icontains=query) |
         Q(role__icontains=query) |
         Q(venue__icontains=query) |
         Q(description__icontains=query))
    ).order_by('-date')

    return render(request, 'employee_events.html', {'events': events, 'query': query})




def admin_dashboard(request):
    # Add your admin dashboard logic here
    #leave = leave_request.objects.all()
    return render(request, 'admin_dashboard.html')

def all_events(request):
    employee = Event.objects.all()
    context = {
        'employee':employee,
    }
    return render(request, 'all_events.html',context)



def all_employee(request):
    emp = EmployeeProfile.objects.all()
    return render(request, 'all_employee.html',{'emp' : emp})

def employee_detail(request, employee_id):
    user_profile = get_object_or_404(EmployeeProfile, employee_id=employee_id)
    # Your view logic here
    return render(request, 'employee_detail.html', {'user_profile': user_profile})

from django.utils.dateparse import parse_date

def eventsrch(request):
    # Get user input values from the POST request
    user_name = request.POST.get('user')
    datepicker = request.POST.get('datepicker')  # Get the selected date in DD/MM/YYYY format

    # Parse the datepicker value into a Python datetime object
    selected_date = None
    if datepicker:
        try:
            selected_date = parse_date(datepicker)
        except ValueError:
            selected_date = None  # Handle invalid date format gracefully
    if user_name:
        try:
            # Try to retrieve a user with the provided username
            sel_user = EmployeeProfile.objects.get(username=user_name)
        except User.DoesNotExist:
            sel_user = None

        if sel_user:
            # Filter events by the user's ID
            users_in_event = Event.objects.filter(employee_name=sel_user)
            if selected_date:
                users_in_event = users_in_event.filter(date=selected_date)
                employee = users_in_event.values('event_name', 'event_type', 'role', 'venue', 'description', 'certificate')
                context = {
                    'sel_user': sel_user,
                    'selected_date': selected_date,
                    'employee': employee,
                }
                return render(request, 'particular_events_date.html', context)
            else:
                employee = users_in_event.values('event_name', 'date', 'event_type', 'role', 'venue', 'description', 'certificate')
                context = {
                    'sel_user': sel_user,
                    'employee': employee,
                }
                return render(request, 'particular_events.html', context)
        else:
            # Handle the case where the user with the given username is not found
            return render(request, 'particular_events.html', {'user_not_found': True})

    elif selected_date:
        users_in_event = Event.objects.filter(date=selected_date.strftime('%Y-%m-%d'))
        employee = users_in_event.values('employee_name','event_name', 'event_type', 'role','venue','description','certificate')
        context = {
            'employee':employee,
            'selected_date':selected_date,
        }
        return render(request, 'events_date.html', context)
            
    else:
        return redirect(request.META['HTTP_REFERER'])
    

from django.shortcuts import render, redirect
from .models import EmployeeProfile
from django.contrib.auth.decorators import login_required
from datetime import datetime

@login_required
def edit_user_profile(request):
    if request.method == 'POST':
        # Get data from the form
        employee_id = request.POST.get('employee_id')

        # Get the existing employee profile if it exists
        try:
            employee_profile = EmployeeProfile.objects.get(employee_id=employee_id)
        except EmployeeProfile.DoesNotExist:
            employee_profile = EmployeeProfile(employee_id=employee_id)

        # Update fields only if they are provided in the form
        employee_name = request.POST.get('employee_name')
        if employee_name:
            employee_profile.employee_name = employee_name

        department = request.POST.get('department')
        if department:
            employee_profile.department = department

        email = request.POST.get('email')
        if email:
            employee_profile.email = email

        mobile_no = request.POST.get('mobile_no')
        if mobile_no:
            employee_profile.phone_number = mobile_no

        aadhar_number = request.POST.get('aadhar_number')
        if aadhar_number:
            employee_profile.aadhar_number = aadhar_number

        gender = request.POST.get('gender')
        if gender:
            employee_profile.gender = gender

        address = request.POST.get('address')
        if address:
            employee_profile.current_address = address

        salary = request.POST.get('salary')
        if salary:
            employee_profile.salary = salary

        date_of_joining_str = request.POST.get('date_of_joining')
        if date_of_joining_str:
            try:
                date_of_joining = datetime.strptime(date_of_joining_str, '%Y-%m-%d').date()
                employee_profile.date_of_joining = date_of_joining
            except ValueError:
                return render(request, 'error.html', {'message': 'Invalid date format'})

        photo = request.FILES.get('photo')
        if photo:
            employee_profile.profile_picture = photo

        cv = request.FILES.get('cv')
        if cv:
            employee_profile.cv = cv

        # Save the EmployeeProfile
        employee_profile.save()

        # Redirect to the profile page or another appropriate page
        return redirect('profile')

    return render(request, 'employee_profile_form.html')




# profile 
from .models import EmployeeProfile               
from django.shortcuts import render, redirect
from .forms import EmployeeProfileForm

@login_required
def profile(request):
    employee_id = request.session.get('employee_id')
    user_profile = EmployeeProfile.objects.get(employee_id=employee_id)

    if request.method == 'POST':
        form = EmployeeProfileForm(request.POST, request.FILES, instance=user_profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = EmployeeProfileForm(instance=user_profile)

    return render(request, 'profile.html', {'user_profile': user_profile, 'form': form})

@login_required
def edit_profile(request):
    employee_id = request.session.get('employee_id')
    user_profile = EmployeeProfile.objects.get(employee_id=employee_id)

    if request.method == 'POST':
        form = EmployeeProfileForm(request.POST, request.FILES, instance=user_profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = EmployeeProfileForm(instance=user_profile)

    return render(request, 'edit_profile.html', {'form': form})


from django.shortcuts import render, redirect
from .models import Event
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .forms import EventForm  # Import the form you created for Event

def add_event(request):
        return render(request, 'add_event.html')

@login_required
def display_event(request):
    if request.method == 'POST':
        # Get form data from the request
        event_name = request.POST.get('event_name')
        event_date = request.POST.get('event_date')
        event_description = request.POST.get('event_description')
        event_type = request.POST.get('event_type')
        role = request.POST.get('role')
        venue = request.POST.get('venue')

        # Use get method to check if 'certificate' is present
        certificate = request.FILES.get('certificate')

        # Get employee information from the session
        # Create a new Event object
        
        employee_id = request.session.get('employee_id')
        employee_name = request.session.get('employee_name')
        # Create a new Event object
        event = Event(
            employee_id=employee_id,
            employee_name = employee_name,
            event_name=event_name,
            date=event_date,
            event_type=event_type,
            role=role,
            venue=venue,
            description=event_description,
            certificate=certificate
        )

        # Save the Event object to the database
        event.save()
        return redirect('employee_events')
        # Redirect to a success page or return a response
    else:
        # Handle GET requests or invalid requests
        return HttpResponse("Invalid request.")


"""def delete_employee(event_id):
    try:
        event = Event.objects.get(event_id=event_id)
        event.delete()
        # No need to return anything here, the event is deleted
    except Event.DoesNotExist:
        # Handle the case where the event doesn't exist if needed
        pass
"""

from django.shortcuts import get_object_or_404, redirect
from .models import Event

def delete_employee(request, event_id):
    event = get_object_or_404(Event, pk=event_id)

    # Allow deletion for both GET and POST requests
    event.delete()

    return redirect('employee_events')

from django.shortcuts import render, HttpResponse, redirect
from .models import Event
from django.shortcuts import render, get_object_or_404
from .models import Event
from .forms import EventForm  # Assuming you have a form for your Event model
from django.shortcuts import redirect

@login_required
def edit_event_employee(request, event_id):
   event = get_object_or_404(Event, pk=event_id)

   if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect('employee_events')  # Redirect to the display event page after editing
   else:
        form = EventForm(instance=event)

   return render(request, 'edit_event.html', {'form': form})



from .models import  Event
from django.shortcuts import render

from django.shortcuts import render
from django.db.models import Count
from .models import Event

def all_event_chart(request):
    top_users = Event.objects.values('employee_name').annotate(event_count=Count('event_name')).order_by('-event_count')[:10]

    # Prepare data for the chart
    labels = [user['employee_name'] for user in top_users]
    data = [user['event_count'] for user in top_users]

    return render(request, 'all_event_chart.html', {'labels': labels, 'data': data})