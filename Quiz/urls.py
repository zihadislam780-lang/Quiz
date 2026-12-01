from django.urls import path
from .views import *


urlpatterns = [
    path('registration/',registration,name='registration'),
    path('login/',login_view,name='login'),
    path('logout/',logout_view,name='logout'),
    path('participant/',participant_info,name='participant_info'),
    path('dashboard/',dashboard,name='dashboard'),
    path("quiz/<int:quiz_id>/",take_quiz, name="take_quiz"),
    path("result/<int:quiz_id>/",result, name="result"),
]