from django.contrib import admin
from django.urls import path
from tickets import views as tv

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", tv.ticket_list, name="ticket_list"),
    path("tickets/new/", tv.ticket_new, name="ticket_new"),
    path("tickets/<int:pk>/", tv.ticket_detail, name="ticket_detail"),
]
