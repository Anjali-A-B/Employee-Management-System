from django.contrib import admin

from .models import Event
from .models import AdminProfile
from .models import EmployeeProfile

admin.site.register(AdminProfile)
admin.site.register(EmployeeProfile)
admin.site.register(Event)

