from django.shortcuts import get_object_or_404, render
from django.http import Http404, HttpResponse
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from AccountApp.form import  InscriptionPatientForm
from AccountApp.forms import AppointmentForm
from AccountApp.models import Patient, Speciality
from AppointmentApp.models import Appointment
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
def home(req,name):
    return HttpResponse(f"<h1>Welcome {name} !!!!!!!!</h1>")
# Create your views here.


#def listSpecialities(request):
#    liste = Speciality.objects.all()
#    return render(request, "accounts/liste.html",
#                  {'specialities': liste})

class ListSpecialityView(ListView):
    model = Speciality
    template_name = "accounts/liste.html"
    context_object_name = "specialities"

class AddSpecialityView(LoginRequiredMixin,CreateView):
    model = Speciality
    template_name = "accounts/form.html"
    fields = '__all__'
    success_url =reverse_lazy('listSpecialities')

@login_required
def detailSpeciality(req, id):
    try:
        speciality = Speciality.objects.get(pk=id)
        liste_doctors = speciality.doctors.all()
    except Speciality.DoesNotExist:
        raise Http404("Doc not found")

    return render(req, "accounts/detail_speciality.html",
                      {'spec': Speciality, 'doctors': liste_doctors})



class ListPatientView(LoginRequiredMixin,ListView):
    model = Patient
    template_name = "accounts/liste_patient.html"
    context_object_name = "patients"



class MesRdvs(LoginRequiredMixin,ListView):
    #model = Appointment
    template_name = "accounts/RendezVousByPatient.html"
    context_object_name = "listerendezvous"
    def get_queryset(self):
        self.patient=get_object_or_404(Patient,pk=self.kwargs['user_id'])
        return (Appointment.objects.filter(patient=self.patient).select_related('doctor'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

class UpdaterdvView(LoginRequiredMixin,   UpdateView):
    model = Appointment
    template_name = "accounts/rdv_patient_form.html"
    #fields = ['reason', 'appointment_date', 'status', 'duration_minutes']
    form_class = AppointmentForm

    def get_success_url(self):
        return reverse('listRendezvousByPatient', args=[self.object.patient_id])

class DeleteAppointment(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = "accounts/confirm_rdv.html"
    success_url = reverse_lazy('listRendezvousByPatient')
    def get_success_url(self):
        return reverse('listRendezvousByPatient', args=[self.object.patient_id])



class PatientCreationForm(CreateView):
    model=Patient
    template_name="accounts/form_patient.html"
    form_class=InscriptionPatientForm
    success_url=reverse_lazy('login')

