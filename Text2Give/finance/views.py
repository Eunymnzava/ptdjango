from django.shortcuts import render
from django.contrib.auth.models import User
from django.views.generic import ListView,CreateView, DeleteView,DetailView
from .models import Donor, Campaign, Donation, Payment
# from finance.forms import DonorForm
from django.urls import reverse_lazy
from .forms import DonorCreationForm,CampaignForm,DonorAuthenticationForm,DonationForm,PaymentForm
from django.contrib.auth.views import LoginView
from django.views.generic.edit import FormView
from django.contrib.auth.mixins import LoginRequiredMixin



# Create your views here.
   
class DonorCreateView(LoginRequiredMixin, CreateView):
    model = Donor
    form_class = DonorCreationForm
    template_name = 'Diamond-create account.html'
    success_url = reverse_lazy('loginpage')

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     context['username'] = self.request.user.username
    #     return context

# only admin can access this page
class DonorListView(ListView):
    template_name= 'donorlist.html'
    model= Donor
    context_object_name  = 'donors' 
    

    def get_queryset (self):
        qs = Donor. objects.all()
        return qs

class DonorDeleteView(DeleteView):
     model = Donor
     template_name = 'donordelete.html'
     success_url = reverse_lazy('donorlist')


class DonorDetailView(DetailView):
    model = Donor
    template_name = 'donor-details.html'
    success_url = reverse_lazy('donorlist')   

class CampaignView(CreateView):
    model = Campaign 
    form_class = CampaignForm
    template_name = 'campaigncreate.html' 

class campaignListView(ListView):
    template_name= 'campaignList.html'
    model= Campaign
    context_object_name  = 'campaign' 
    

    def get_queryset (self):
        qs = Campaign. objects.all()
        return qs

class DonorLoginView(LoginView):
    template_name= 'loginpage.html'
    form_class = DonorAuthenticationForm
    success_url = reverse_lazy('donation')



class DonationView(FormView):
    template_name = 'donation.html'
    form_class = DonationForm
    success_url = reverse_lazy('payment')  # Redirect to the success URL upon successful form submission

    def form_valid(self, form):
        # Process the form data
        campaign = form.cleaned_data['campaign']
        amount = form.cleaned_data['amount']
        message = form.cleaned_data['message']

        # Save the data to the database
        Donation.objects.create(
            campaign=campaign,
            amount=amount,
            message=message
        )
        return super().form_valid(form)
    

class PaymentView(FormView):
    template_name = 'payment.html'
    form_class = PaymentForm
    success_url = reverse_lazy('loginpage')  # Redirect to the success URL upon successful form submission

    def form_valid(self, form):
        # Process the form data
        mobile = form.cleaned_data['mobile']
        bank = form.cleaned_data['bank']
        message = form.cleaned_data['message']

        # Save the data to the database
        Payment.objects.create(
            mobile=mobile,
            bank=bank,
            message=message
        )
        return super().form_valid(form)
    
class ViewCampaign(FormView):
    template_name = 'view-campaign.html'
        
