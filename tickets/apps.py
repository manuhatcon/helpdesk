from django.apps import AppConfig

class TicketsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "tickets"     # <- MUST be exactly "tickets"
    label = "tickets"    # <- explicit label to match the app name
