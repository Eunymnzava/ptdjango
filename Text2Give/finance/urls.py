from finance.views import  DonorListView,DonorDeleteView, DonorDetailView, DonorCreateView,CampaignView,campaignListView,DonorLoginView,DonationView,PaymentView
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

urlpatterns = [
    path('donorlist/', DonorListView.as_view(), name='donorlist'),
    path('createdonor/', DonorCreateView.as_view(), name='Diamond-create account'),
    path('donorlist/delete/<int:pk>', DonorDeleteView.as_view(), name='donordelete'),
    path('donorlist/detail/<int:pk>', DonorDetailView.as_view(), name='donor-details'),
    path('campaign/', CampaignView.as_view(), name='campaign'),
    path('campaignList/', campaignListView.as_view(), name='campaignList'),
    path('login/', DonorLoginView.as_view(), name='loginpage'),
    path('', lambda request: redirect('login/', permanent=False)),
    path('donate/', DonationView.as_view(), name='donation'),
    path('payHere/', PaymentView.as_view(), name='payment'),
    path('viewcampaign/', PaymentView.as_view(), name='viewcampaign'),


]
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)