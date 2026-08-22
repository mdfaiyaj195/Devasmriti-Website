import random
import requests
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Q
from .models import Profile   # Only Profile comes from App2
from Devasmriti_App.models import Donation
from Devasmriti_App.views import items_views
from Devasmriti_App.models import items

def logout_view(request):
    # Clear all session data
    request.session.flush()

    # Optional: add a message
    messages.success(request, "You have been logged out successfully!")

    # Redirect to login page
    return redirect("index")   # or your login page url name

# Send OTP
def send_otp_view(request):
    if request.method == "POST":
        mobile = request.POST.get('mobile')

        if not mobile:
            messages.error(request, "Please enter a valid mobile number.")
            return redirect("send_otp")

        # Prefix country code
        full_mobile = "91" + str(mobile)

        # Generate 4-digit OTP
        otp = random.randint(1000, 9999)

        # Save in session
        request.session['mobile'] = full_mobile
        request.session['otp'] = otp

        # 👉 (Here you would integrate SMS API to actually send the OTP)

        return redirect('verify_otp')

    return render(request, 'index.html')


# Verify OTP
def verify_otp_view(request):
    if request.method == "POST":
        user_otp = request.POST.get('otp_user')
        session_otp = request.session.get('otp')
        session_mobile = request.session.get('mobile')
        

        if not session_mobile:
            messages.error(request, "Session expired. Please login again.")
            return render(request, "index.html")

        if str(user_otp).strip() == str(session_otp).strip():
            # ✅ Create or get profile with this phone
            profile, created = Profile.objects.get_or_create(
                profile_phone=session_mobile
            )

            # Save phone in session for further use
            request.session["phone"] = session_mobile
            profile_image = profile.profile_image.url if profile.profile_image else None

            if created:
                messages.success(request, "New profile created successfully!")
            else:
                messages.info(request, "Welcome back to Devasmriti Website!")

            return render(request, 'index_login.html', {'profile_image': profile_image})
        
        messages.error(request, "Invalid OTP!")
        return render(request, "index.html")

    return render(request, 'verify.html', {'OTP': request.session.get('otp')})


# def Profile_login(request):
#     return render(request, 'Profile.html')


def Profile_login(request):
    profile_id = request.session.get("profile_id")

    if not profile_id:
        return redirect("send_otp")  # session expired or not logged in
    
    try:
        profile = Profile.objects.get(id=profile_id)
        profile_image = profile.profile_image.url if profile.profile_image else None
        overall_total = Donation.objects.aggregate(total=Sum('donate_amount'))['total'] or 0
    except Profile.DoesNotExist:
        return redirect("send_otp")

    return render(request, "Profile.html", {"profile": profile, 'overall_total': overall_total, 'profile_image': profile_image})


def Profile_Details(request):
    overall_total = Donation.objects.aggregate(total=Sum('donate_amount'))['total'] or 0
    user_total = 0

    mobile = request.session.get("mobile")  # mobile saved at login (send_otp_view)
    profile_image = request.session.get("profile_image")

    if not mobile:
        messages.error(request, "You must login first.")
        return redirect("send_otp")   # redirect to login if no session
    
    if mobile:
        try:
            profile = Profile.objects.get(profile_phone=mobile)
            user_total = Donation.objects.filter(
                Q(donor_name=profile.profile_name) | Q(donor__username=profile.profile_name)
            ).aggregate(total=Sum("donate_amount"))["total"] or 0
        except Profile.DoesNotExist:
            user_total = 0

    # Get or create profile linked to mobile
    profile, created = Profile.objects.get_or_create(profile_phone=mobile)

    if request.method == "POST":

        # ✅ Case 1: only image upload
        if 'profile_image' in request.FILES and not any(
            key in request.POST for key in ['profile_name', 'profile_email', 'profile_gotra']
        ):
            profile.profile_image = request.FILES.get('profile_image')
            profile.save()
            messages.success(request, "Profile image updated successfully!")
            return render(request, 'Profile_Details.html', {'Data': profile})

        # ✅ Case 2: update all fields
        profile.profile_name = request.POST.get('profile_name') or profile.profile_name
        profile.profile_email = request.POST.get('profile_email') or profile.profile_email
        profile.profile_phone = request.POST.get('profile_phone') or profile.profile_phone
        profile.profile_gotra = request.POST.get('profile_gotra') or profile.profile_gotra

        if 'profile_image' in request.FILES:
            profile.profile_image = request.FILES['profile_image']

        profile.save()

        # only use profile image show templates right corner
        profile_image = profile.profile_image.url if profile.profile_image else None

        if created:
            messages.success(request, "Profile created successfully!")
        else:
            messages.success(request, "Profile updated successfully!")

        return render(request, 'Profile_Details.html', {'Data': profile, 'overall_total': overall_total, "profile_image":profile_image})

    # ✅ GET request → show profile
    profile_image = profile.profile_image.url if profile.profile_image else None
    return render(request, 'Profile_Details.html', {'Data': profile, 'overall_total': overall_total, "total_donation_amount": user_total, "profile_image":profile_image})


def index_login(request):
    mobile = request.session.get("mobile") 

    if not mobile:
        messages.error(request, "You must login first.")
        return redirect("send_otp")   # redirect to login if no session
    
    if mobile:
        try:
            profile = Profile.objects.get(profile_phone=mobile)
        except Profile.DoesNotExist:
            profile_image = None
        profile_image = profile.profile_image.url if profile.profile_image else None
        items_list = items_views()
        return render(request, "index_login.html", {"items": items_list, "profile_image": profile_image})

def About_login(request):
    mobile = request.session.get("mobile") 

    if not mobile:
        messages.error(request, "You must login first.")
        return redirect("send_otp")   # redirect to login if no session
    
    if mobile:
        try:
            profile = Profile.objects.get(profile_phone=mobile)
        except Profile.DoesNotExist:
            profile_image = None
        profile_image = profile.profile_image.url if profile.profile_image else None
        return render(request, "About_login.html", {"profile_image":profile_image})

def Contact_login(request):
    mobile = request.session.get("mobile") 

    if not mobile:
        messages.error(request, "You must login first.")
        return redirect("send_otp")   # redirect to login if no session

    if mobile:
        try:
            profile = Profile.objects.get(profile_phone=mobile)
        except Profile.DoesNotExist:
            profile_image = None
        profile_image = profile.profile_image.url if profile.profile_image else None
    return render(request, "contact_login.html", {"profile_image": profile_image})

def Compaigns_login(request):
    mobile = request.session.get("mobile") 

    if not mobile:
        messages.error(request, "You must login first.")
        return redirect("send_otp")   # redirect to login if no session

    if mobile:
        try:
            profile = Profile.objects.get(profile_phone=mobile)
        except Profile.DoesNotExist:
            profile_image = None
        profile_image = profile.profile_image.url if profile.profile_image else None
    items_list = items_views()
    return render(request, "compaigns_login.html", {"items": items_list, "profile_image": profile_image})
























# import pyotp
# from django.conf import settings

# def send_otp_view(request):
#     if request.method == "POST":
#         mobile = request.POST.get('mobile')
#         if not mobile:
#             messages.error(request, "Please enter a valid mobile number.")
#             return redirect("send_otp")

#         full_mobile = "91" + str(mobile)

#         # ✅ Generate HOTP
#         secret = pyotp.random_base32()  # per-session secret
#         hotp = pyotp.HOTP(secret)
#         counter = 1  # could increment per login attempt
#         otp = hotp.at(counter)

#         # Save in session
#         request.session['mobile'] = full_mobile
#         request.session['otp_secret'] = secret
#         request.session['otp_counter'] = counter

#         send_sms(full_mobile, otp)  # actually send the OTP
#         print(f"Sending OTP {otp} to {full_mobile}")  # optional for debugging

#         return redirect('verify_otp')

#     return render(request, 'index.html')



# # Verify OTP
# def verify_otp_view(request):
#     if request.method == "POST":
#         user_otp = request.POST.get('otp_user')
#         secret = request.session.get('otp_secret')
#         counter = request.session.get('otp_counter')
#         session_mobile = request.session.get('mobile')

#         if not session_mobile or not secret:
#             return HttpResponse("Session expired. Please login again.")

#         hotp = pyotp.HOTP(secret)

#         if hotp.verify(user_otp, counter):
#             # ✅ Valid OTP
#             profile, created = Profile.objects.get_or_create(
#                 profile_phone=session_mobile
#             )
#             request.session["mobile"] = session_mobile
#             if created:
#                 messages.success(request, "New profile created successfully!")
#             else:
#                 messages.info(request, "Welcome back!")

#             # increment counter so same OTP can't be reused
#             request.session['otp_counter'] = counter + 1

#             return redirect('index_login')

#         return HttpResponse("Invalid OTP!")

#     return render(request, 'verify.html')

# # use to send otp and verify otp
# def send_sms(mobile, otp):
#     authkey = settings.MSG91_AUTH_KEY       # Must be set in settings.py
#     sender = settings.MSG91_SENDER_ID 
#     url = "https://api.msg91.com/api/sendhttp.php"  # MSG91 HTTP API

#     params = {
#         "authkey": authkey,
#         "mobiles": mobile,                   # e.g., "919876543210"
#         "message": f"Your OTP is {otp}",    # Message text
#         "sender": sender,
#         "route": "4",                        # Route depends on MSG91 plan
#         "country": "91"
#     }

#     response = requests.get(url, params=params)
#     print(response.status_code, response.text)  # Check response for errors
