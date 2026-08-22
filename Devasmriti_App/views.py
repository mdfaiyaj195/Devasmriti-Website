from django.shortcuts import render,redirect
from .models import items
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from .models import Donation, items 
# from Devasmriti_App.models import items
from django.db.models import Sum
from Devasmriti_App2.models import Profile 



def index2(request):
    return render(request, 'Base_file.html')

def item_index(request):
    if request.method=="POST":
        IMAGE=request.FILES.get('image')
        NAME=request.POST['name']
        LOCATION=request.POST['location']
        DATE=request.POST['date']

        Data = items(
            image=IMAGE,
            name=NAME,
            location=LOCATION,
            date=DATE,
        )
        Data.save()
        return render(request, 'Add_item.html')
    return render(request, 'Add_item.html')

def items_views():
    items_list = items.objects.all()
    return items_list

def debug_items(request):
    """Debug view to check what's in the database"""
    items_list = items.objects.all()
    debug_info = []
    for item in items_list:
        debug_info.append({
            'id': item.id,
            'name': item.name,
            'image': str(item.image),
            'image_url': item.image.url if item.image else 'No image',
            'location': item.location,
            'date': item.date
        })
    return HttpResponse(f"<pre>{debug_info}</pre>")

def index(request):
    items_list = items_views()
    return render(request, 'index.html', {'items': items_list})

def About(request):
    return render(request, 'About.html')

def Contact(request):
    return render(request, 'Contact.html')

def Compaigns(request):
    items_list = items_views()
    return render(request, 'Compaigns.html', {'items': items_list})

def donation_view(request, id):
    items_list = items_views()
    item_qs = items.objects.filter(id=id)
    return render(request, 'Donation.html', {'items': item_qs, "items_list": items_list})

def Donation_login(request, id):
    items_list = items_views()
    item_qs = items.objects.filter(id=id)
    return render(request, 'Donation_login.html', {'items': item_qs, "items_list": items_list})

def items_list(request):
    overall_total = Donation.objects.aggregate(total=Sum('donate_amount'))['total'] or 0
    all_items = items.objects.all().order_by('-date')  # latest first
    user_data = Profile.objects.all()
    User_count = 0
    for data in user_data :
        User_count += 1
    return render(request, "items_list.html", {"items": all_items, "overall_total": overall_total, "Total_user": User_count})


def process_donation(request, id):
    mobile = request.session.get("mobile")  # stored at OTP login
    if not mobile:
        messages.error(request, "First login and then you can donate!.")
        return redirect("index")


    # Use mobile from session to get profile
    try:
        profile = Profile.objects.get(profile_phone=mobile)
    except Profile.DoesNotExist:
        messages.error(request, "Profile does not exist!.")
        return redirect("index")

    if not profile.profile_email:
        messages.error(request, "Please add Email Id is required for donate.")
        return redirect("Details")

    if request.method == "POST":
        amount = request.POST.get("amount")
        description = request.POST.get("description", "")

        if not id:
            messages.error(request, "No item selected for donation.")
            return redirect("Donate", id=id)
        item = get_object_or_404(items, id=id)

        if not amount:
            messages.error(request, "Please enter a valid donation amount.")
            return redirect("Donate", id=id)

        Donation.objects.create(
            item=item,
            donor=request.user,
            donor_name=profile.profile_name or request.user.username,
            mobile_number=profile.profile_phone,
            email=profile.profile_email,
            donate_amount=amount,
            description=description,
        )

        messages.success(request, f"Thank you {profile.profile_name or request.user.username} for donating ₹{amount}!")
        return redirect("index_login")

    return render(request, "index.html")





def donations_summary(request):
    donations_per_user = (
        Donation.objects.values("donor__username")
        .annotate(total_donated=Sum("donate_amount"))
        .order_by("-total_donated")
    )
    total_donations = Donation.objects.aggregate(total=Sum("donate_amount"))["total"] or 0
    
    return render(request, "donations_summary.html", {
        "donations_per_user": donations_per_user,
        "total_donations": total_donations
    })
