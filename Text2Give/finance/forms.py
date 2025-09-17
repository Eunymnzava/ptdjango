from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import get_user_model 
from .models import Donor,Campaign, Payment

class DonorCreationForm(UserCreationForm):
    # Ensure to include the required password fields
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter Password'})
    )
    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm Password'}),
        help_text='Enter the same password as above, for verification.'
    )
    
    class Meta:
        model = Donor
        fields = ('username', 'email', 'phonenumber', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phonenumber': forms.TextInput(attrs={'class': 'form-control'}),
        }


class CampaignForm(forms.ModelForm):
    class Meta:
        model = Campaign
        fields = ['name', 'description','goal_amount']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Campaign Name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Campaign Description', 'rows': 4}),
            'goal_amount': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Goal Amount'}),
        }   



Donor= get_user_model()
class DonorAuthenticationForm (AuthenticationForm):
    class Meta:
        model=Donor
        fields=['username', 'password']


class DonationForm(forms.Form):
    CAMPAIGN_CHOICES = [
        ('campaign1', 'Campaign 1'),
        ('campaign2', 'Campaign 2'),
        ('campaign3', 'Campaign 3'),
    ]

    campaign = forms.ChoiceField(choices=CAMPAIGN_CHOICES, label="Select Campaign")
    amount = forms.DecimalField(max_digits=10, decimal_places=2, label="Donation Amount")
    message = forms.CharField(widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Create your message Here'}), label="Message")


class PaymentForm(forms.Form):
    MOBILE_CHOICES = [
        ('choice1', 'M-PESA'),
        ('choice2', 'TIGO PESA'),
        ('choice3', 'AIRTEL MONEY'),
        ('choice4', 'HALO PESA'),
        ('choice5', 'EZY PESA'),
        ('choice6', 'AZAM PESA'),
    ]
    mobile = forms.ChoiceField(choices=MOBILE_CHOICES, label="Select")

    BANK = [
        ('choice1', 'CRDB'),
        ('choice2', 'NMB'),
        ('choice3', 'NBC'),
        ('choice4', 'ABSA'),
        ('choice5', 'FINCA'),
        ('choice6', 'Exim'),
        ('choice7', 'Equity'),
        ('choice8', 'STANBIC'),
        ('choice9', 'BOA'),
        ('choice10', 'Amana'),
    ]
    bank = forms.ChoiceField(choices=BANK, label="Select")
   
    message = forms.CharField(widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Write Your Message'}), label="Message")