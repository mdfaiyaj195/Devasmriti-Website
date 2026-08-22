from django.shortcuts import render, redirect, get_object_or_404
from datetime import datetime
from .models import Certificate
from django.db.models import Q
from django.core.paginator import Paginator
from datetime import date
from django.contrib import messages
from django.contrib.auth import authenticate, login
from Devasmriti_App.models import Donation, items
from django.db.models import Sum
from Devasmriti_App2.models import Profile 


# Create your views here.


def admin_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request, username=email, password=password)
        if user is not None and user.is_staff:  # only allow admins
            login(request, user)
            messages.success(request, "Welcome Back Admin Office!")
            return redirect("Basefile_user")  # change to your admin home page
        else:
            messages.error(request, "Invalid email or password")
            return render(request, "index.html")

    return render(request, "index.html")


def daan_certificate(request):
    overall_total = Donation.objects.aggregate(total=Sum('donate_amount'))['total'] or 0
    overall_total = Donation.objects.aggregate(total=Sum('donate_amount'))['total'] or 0
    user_total = 0

    mobile = request.session.get("mobile")
    if not mobile:
        messages.error(request, "You must login first.")
        return redirect("index")   # redirect to login if no session
    if mobile:
        try:
            profile = Profile.objects.get(profile_phone=mobile)
            profile_image = profile.profile_image.url if profile.profile_image else None
            user_total = Donation.objects.filter(
                Q(donor_name=profile.profile_name) | Q(donor__username=profile.profile_name)
            ).aggregate(total=Sum("donate_amount"))["total"] or 0
        except Profile.DoesNotExist:
            user_total = 0
    
    if request.method == "POST":
        CERTIFICATE_NAME=request.POST['certificate_name']
        CERTIFICATE_EMAIL=request.POST['certificate_email']
        CERTIFICATE_PAN=request.POST['certificate_pan']
        CERTIFICATE_ADDRESS=request.POST['certificate_address']
        CERTIFICATE_CAUSE=request.POST['certificate_cause']
        Data = Certificate(
            certificate_name= CERTIFICATE_NAME,
            certificate_email= CERTIFICATE_EMAIL,
            certificate_pan= CERTIFICATE_PAN,
            date= datetime.now().strftime('%d %B %Y'),
            certificate_address= CERTIFICATE_ADDRESS,
            certificate_cause=CERTIFICATE_CAUSE,
        )
        Data.save()
    return render(request, 'Certificate_form.html', {"overall_total": overall_total, "total_donation_amount": user_total, "profile_image": profile_image})

def certificate_download(request):
    """List all certificates with search and filtering"""
    certificate_qs = Certificate.objects.all().order_by('-date')
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        certificate_qs = certificate_qs.filter(
            Q(certificate_name__icontains=search_query) |
            Q(certificate_email__icontains=search_query) |
            Q(certificate_pan__icontains=search_query) |
            Q(certificate_address__icontains=search_query) |
            Q(certificate_cause__icontains=search_query) 
        )
    
    # (Optional) Filtering — remove follow_up because your Certificate model has no follow_up_date field
    follow_up_filter = request.GET.get('follow_up')
    if follow_up_filter == 'today':
        certificate_qs = certificate_qs.filter(date__date=date.today())
    elif follow_up_filter == 'overdue':
        certificate_qs = certificate_qs.filter(date__date__lt=date.today())
    
    # ✅ Use queryset, not model
    paginator = Paginator(certificate_qs, 10)  # Show 10 per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    overall_total = Donation.objects.aggregate(total=Sum('donate_amount'))['total'] or 0
    user_data = Profile.objects.all()
    User_count = 0
    for data in user_data :
        User_count += 1
    
    context = {
        'overall_total': overall_total,
        'Total_user': User_count,
        'page_obj': page_obj,
        'search_query': search_query,
        'follow_up_filter': follow_up_filter,
    }
    
    return render(request, 'Certificate.html', context)


def Basefile_login(request):
    user_data = Profile.objects.all()
    User_count = 0
    for data in user_data :
        User_count += 1
    overall_total = Donation.objects.aggregate(total=Sum('donate_amount'))['total'] or 0
    return render(request, 'Basefile_for_login.html', {"overall_total": overall_total, "Total_user": User_count})

# def Add_item(request):
#     return render(request, 'Add_item.html')

# Certificate Details
def certificate_detail(request, pk):
    overall_total = Donation.objects.aggregate(total=Sum('donate_amount'))['total'] or 0
    certificate = get_object_or_404(Certificate, pk=pk)
    return render(request, "certificate_details.html", {"certificate": certificate, "overall_total": overall_total})


# Edit / Update Certificate
def certificate_edit(request, pk):
    certificate = get_object_or_404(Certificate, pk=pk)
    if request.method == "POST":
        certificate.certificate_name = request.POST.get("certificate_name")
        certificate.certificate_email = request.POST.get("certificate_email")
        certificate.certificate_pan = request.POST.get("certificate_pan")
        certificate.certificate_address = request.POST.get("certificate_address")
        certificate.certificate_cause = request.POST.get("certificate_cause")
        certificate.save()
        messages.success(request, "Certificate updated successfully!")
        return redirect("certificate_detail", pk=pk)
    return render(request, "certificate_edit.html", {"certificate": certificate})


# Delete Certificate
def certificate_delete(request, pk):
    certificate = get_object_or_404(Certificate, pk=pk)

    if request.method == "POST":
        # Real delete (remove from DB)
        certificate.delete()
        messages.success(request, "Certificate deleted successfully!")
    # If not POST → just redirect back without deleting
    return redirect("Download_Certificate")


def donations_list(request):
    """
    Show all donations with totals per donor and per item.
    """
    # All donations
    all_donations = Donation.objects.select_related('donor', 'item').order_by('-donated_at')

    # Total User Login 
    user_data = Profile.objects.all()
    User_count = 0
    for data in user_data :
        User_count += 1

    # Total donated per donor
    # total_per_donor = (
    #     Donation.objects
    #     .filter(donor__isnull=False)
    #     .values('donor__name')
    #     .annotate(total_amount=Sum('donate_amount'))
    #     .order_by('-total_amount')
    # )

    # # Total donated per item
    # total_per_item = (
    #     Donation.objects
    #     .values('item__name')
    #     .annotate(total_amount=Sum('donate_amount'))
    #     .order_by('-total_amount')
    # )

    # Overall total
    overall_total = Donation.objects.aggregate(total=Sum('donate_amount'))['total'] or 0

    context = {
        'all_donations': all_donations,
        'overall_total': overall_total,
        'Total_user' : User_count,
    }

    return render(request, 'Donation_list.html', context)

def donation_edit(request, id):
    items_data = get_object_or_404(items, id=id)

    if request.method == "POST":
        items_data.name = request.POST.get("name")
        items_data.location = request.POST.get("location")

        # Convert input string to datetime
        date_str = request.POST.get("date")
        if date_str:
            items_data.date = datetime.strptime(date_str, "%Y-%m-%dT%H:%M")

        # Handle image update (if uploaded)
        if "image" in request.FILES:
            items_data.image = request.FILES["image"]

        items_data.save()
        messages.success(request, "Donation updated successfully!")
        return redirect("items_list")   # 👈 fix redirect name here

    return render(request, "edit_items.html", {"data": items_data})


def donation_delete(request, id):
    data = get_object_or_404(items, id=id)
    data.delete()
    messages.success(request, "Donation deleted successfully!")
    return redirect("items_list")

