from .views import *
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView


urlpatterns = [
    path('home/<str:name>', home,name='home.Page'),
    #path('specialities/', listSpecialities, name='listSpecialities'),
    path('specialities/', ListSpecialityView.as_view(), name='listSpecialities'),
    path('specialities/create/', AddSpecialityView.as_view(), name='addSpeciality'),

    path('specialities/<int:id>', detailSpeciality, name='detailSpeciality'),

    path('patients/', ListPatientView.as_view(), name='listPatients'),
    path('patients/<int:user_id>/rendezvous/', MesRdvs.as_view(), name='listRendezvousByPatient'),
    path('patients/<int:pk>/rendezvous/update/', UpdaterdvView.as_view(), name='updateRendezvous'),

    path('patients/<int:pk>/rendezvous/delete/', DeleteAppointment.as_view(), name='deleteRendezvous'),

    path('login/', LoginView.as_view(
        template_name='accounts/login_form.html',
    ), name='login'),

    path('logout/', LogoutView.as_view(), name='logout'),

    path('patients/register', PatientCreationForm.as_view(), name='Patient_register')


]
