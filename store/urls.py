from django.urls import path

from . import views

app_name = 'store'

urlpatterns = [
    path('', views.DoctorListView.as_view(), name='doctor_list'),
    path('doctor/<int:pk>/', views.DoctorDetailView.as_view(), name='doctor_detail'),
]
