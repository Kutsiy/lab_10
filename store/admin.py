from django.contrib import admin
from .models import Doctor, Patient, Appointment


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'specialty', 'is_active']
    list_filter = ['specialty', 'is_active']
    search_fields = ['first_name', 'last_name', 'specialty']
    list_editable = ['is_active']


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'phone', 'is_active']
    list_filter = ['is_active']
    search_fields = ['first_name', 'last_name', 'email', 'phone']


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['doctor', 'patient', 'date', 'confirmed']
    list_filter = ['doctor', 'patient', 'confirmed']
    search_fields = ['doctor__first_name', 'doctor__last_name', 'patient__first_name', 'patient__last_name']
    readonly_fields = ['created_at']
    list_editable = ['confirmed']
    list_per_page = 25
