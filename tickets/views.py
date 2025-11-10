from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils.crypto import get_random_string
from .models import Ticket

@login_required
def ticket_list(request):
    q = request.GET.get("q", "")
    qs = Ticket.objects.all().order_by("-created_at")
    if q:
        qs = qs.filter(issue__icontains=q)
    return render(request, "tickets/list.html", {"tickets": qs, "q": q})

@login_required
def ticket_new(request):
    if request.method == "POST":
        t = Ticket.objects.create(
            ref_no=get_random_string(8).upper(),
            requester=request.user,
            department=request.POST.get("department",""),
            system_type=request.POST["system_type"],
            issue=request.POST["issue"],
            est_budget=request.POST.get("est_budget",""),
            priority=request.POST.get("priority","P3"),
        )
        return redirect("ticket_detail", pk=t.pk)
    return render(request, "tickets/new.html")

@login_required
def ticket_detail(request, pk):
    t = get_object_or_404(Ticket, pk=pk)
    return render(request, "tickets/detail.html", {"t": t})
