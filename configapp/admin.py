from django.contrib import admin

from configapp.models import *

admin.site.register([Room_type, Room_size, Rooms, Users, Employee, Deal])
