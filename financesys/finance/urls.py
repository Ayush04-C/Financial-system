from django.urls import path

from . import views

urlpatterns = [
    path("", views.home),
    path("users/", views.users),
    path("records/", views.records),
    path("records/<int:record_id>/", views.record_detail),
    path("summary/", views.summary),
    path("summary/details/", views.summary_details),
]