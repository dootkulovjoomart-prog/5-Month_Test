from django.urls import path 
from .views import registration_api_view , authorization_api_view

urlpatterns = [
    path('api/v1/registrations/', registration_api_view),
    path('api/v1/registrations/authorizations/', authorization_api_view)

]