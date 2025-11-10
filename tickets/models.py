from django.db import models
from django.contrib.auth import get_user_model

class Ticket(models.Model):
    SYSTEM_CHOICES = [
        ("LAPTOP_DESKTOP", "Laptop/Desktop"),
        ("PRINTER_SCANNER", "Printer/Scanner"),
        ("SOFTWARE", "Software Related"),
        ("OTHER", "Others"),
    ]
    STATUS = [
        ("NEW","NEW"),
        ("IN_PROGRESS","IN_PROGRESS"),
        ("PENDING","PENDING"),
        ("RESOLVED","RESOLVED"),
        ("CLOSED","CLOSED"),
    ]
    PRIORITY = [("P1","P1"),("P2","P2"),("P3","P3"),("P4","P4")]

    ref_no       = models.CharField(max_length=20, unique=True)
    requester    = models.ForeignKey(get_user_model(), on_delete=models.PROTECT, related_name="requested_tickets")
    department   = models.CharField(max_length=100, blank=True)
    date_filed   = models.DateField(auto_now_add=True)
    system_type  = models.CharField(max_length=20, choices=SYSTEM_CHOICES)
    issue        = models.TextField()
    proposed_solution = models.TextField(blank=True)
    action_taken = models.TextField(blank=True)
    est_budget   = models.CharField(max_length=50, blank=True)
    resolved     = models.BooleanField(default=False)
    priority     = models.CharField(max_length=2, choices=PRIORITY, default="P3")
    status       = models.CharField(max_length=12, choices=STATUS, default="NEW")
    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.ref_no} - {self.issue[:30]}"
