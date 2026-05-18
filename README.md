 #Research Problem

How can airline passengers book flights, submit travel information, and complete payment entirely online without needing to visit a travel agency or airline office? Many travelers waste time handling bookings manually or through complicated systems. This project solves that problem by providing a simple and fully digital airline booking experience.

#Motivation

This project is important because it modernises the airline booking process and allows passengers to complete everything from home. Users can choose a destination, enter passenger and passport details, select a travel date, and complete payment online. The platform improves convenience, saves time, and reduces the need for physical paperwork or office visits. It is especially useful for people with busy schedules who want a fast and efficient booking experience.

#Control Flow

The user opens the page. First, they pick a country. The price shows up. Then the passenger form unlocks. The user fills in their info. When all fields are done, the payment section unlocks. The user enters card details and clicks Confirm. A thank you page opens with the booking info.

#Implementation Strategy

Booking_System/
├── Moon_Airline/
│   ├── migrations/
│   ├── templates/
│   │   └── home.html
│   ├── static/
│   │   ├── style.css
│   │   ├── script.js
│   │   └── logo.png
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── apps.py
├── mysite/
├── db.sqlite3
├── manage.py
└── README.md

# How to run
cd Booking_System
venv\Scripts\activate
python manage.py migrate
python manage.py runserver
