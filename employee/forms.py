from django import forms
from .models import AdminProfile


class AdminProfileForm(forms.ModelForm):
    class Meta:
        model = AdminProfile
        fields = '__all__'


from .models import Event


from django import forms
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['employee_id','employee_name','event_name', 'date', 'event_type', 'role', 'venue', 'description', 'certificate']

from .models import EmployeeProfile

class EmployeeProfileForm(forms.ModelForm):
    class Meta:
        model = EmployeeProfile
        fields = '__all__'
