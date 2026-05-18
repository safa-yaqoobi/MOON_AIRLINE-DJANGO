from django.db import models

class Booking(models.Model):

    COUNTRY_CHOICES = [
        ('Pakistan', 'Pakistan'),
        ('India', 'India'),
        ('Saudi Arabia', 'Saudi Arabia'),
        ('Turkey', 'Turkey'),
        ('Iran', 'Iran'),
    ]

    country = models.CharField(max_length=100, choices=COUNTRY_CHOICES)

    travel_date = models.DateField()

    full_name = models.CharField(max_length=200)

    passport_number = models.CharField(max_length=100)

    email = models.EmailField()

    dob = models.DateField()

    gender = models.CharField(max_length=20)

    issuing_country = models.CharField(max_length=100)

    expiry_date = models.DateField()

    card_name = models.CharField(max_length=200)

    card_number = models.CharField(max_length=16)

    expiry_month = models.CharField(max_length=2)

    expiry_year = models.CharField(max_length=2)

    cvv = models.CharField(max_length=3)


    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name