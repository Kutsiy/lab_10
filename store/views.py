from django.db.models import Count, Q
from django.shortcuts import render, get_object_or_404
from django.views.generic import DetailView, ListView

from .models import Doctor


def doctor_list(request):
    search = request.GET.get('search', '').strip()
    doctors = Doctor.objects.order_by('last_name', 'first_name').annotate(appointment_count=Count('appointments'))
    if search:
        doctors = doctors.filter(
            Q(first_name__icontains=search)
            | Q(last_name__icontains=search)
            | Q(specialty__icontains=search)
        )
    return render(request, 'store/doctor_list.html', {
        'doctors': doctors,
        'search': search,
        'total_doctors': doctors.count(),
        'total_appointments': doctors.aggregate(total=Count('appointments'))['total'],
    })


def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    return render(request, 'store/doctor_detail.html', {'doctor': doctor})


class DoctorListView(ListView):
    model = Doctor
    template_name = 'store/doctor_list.html'
    context_object_name = 'doctors'
    paginate_by = 10

    def get_queryset(self):
        queryset = Doctor.objects.order_by('last_name', 'first_name').annotate(appointment_count=Count('appointments'))
        search = self.request.GET.get('search', '').strip()
        if search:
            queryset = queryset.filter(
                Q(first_name__icontains=search)
                | Q(last_name__icontains=search)
                | Q(specialty__icontains=search)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search'] = self.request.GET.get('search', '').strip()
        context['total_doctors'] = self.get_queryset().count()
        context['total_appointments'] = self.get_queryset().aggregate(total=Count('appointments'))['total']
        return context


class DoctorDetailView(DetailView):
    model = Doctor
    template_name = 'store/doctor_detail.html'
    context_object_name = 'doctor'
