from django.shortcuts import render
from .models import Booking


def home(request):

    context = {}

    if request.method == "POST":

        country = request.POST.get("country")

        travel_date = request.POST.get("travelDate") or None

        full_name = request.POST.get("fullName")

        passport_number = request.POST.get("passportNumber")

        email = request.POST.get("email")

        dob = request.POST.get("dob") or None

        gender = request.POST.get("gender")

        issuing_country = request.POST.get("issuingCountry")

        expiry_date = request.POST.get("expiryDate") or None

        card_name = request.POST.get("cardName")

        card_number = request.POST.get("cardNumber")

        expiry_month = request.POST.get("expiryMonth")

        expiry_year = request.POST.get("expiryYear")

        cvv = request.POST.get("cvv")

        errors = []

        if not country:
            errors.append("Please choose a country")

        if not travel_date:
            errors.append("Please choose a travel date")

        if len(card_number) != 16:
            errors.append("Card number must be 16 digits")

        if len(cvv) != 3:
            errors.append("CVV must be 3 digits")

        if not errors:

            Booking.objects.create(

                country=country,

                travel_date=travel_date,

                full_name=full_name,

                passport_number=passport_number,

                email=email,

                dob=dob,

                gender=gender,

                issuing_country=issuing_country,

                expiry_date=expiry_date,

                card_name=card_name,

                card_number=card_number,

                expiry_month=expiry_month,

                expiry_year=expiry_year,

                cvv=cvv,
            )

            context["success_message"] = (
                "Your ticket has been sent to your email successfully!"
            )

        else:

            context["errors"] = errors

    return render(request, "home.html", context)