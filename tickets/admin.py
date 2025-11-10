from django.contrib import admin
from .models import Ticket

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("ref_no","requester","department","system_type","priority","status","resolved","created_at")
    list_filter = ("system_type","priority","status","resolved","department","created_at")
    search_fields = ("ref_no","issue","proposed_solution","action_taken","department")
