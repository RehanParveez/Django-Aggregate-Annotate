from django.urls import path
from practice.views import PracticeView

urlpatterns = [
    path('', PracticeView.as_view(), name='practice')
]
