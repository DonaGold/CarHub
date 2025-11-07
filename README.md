# 🚗 CarHub — Django Car Renting & Buying Platform

CarHub is a full-featured Django web application that allows users to **browse, rent, and buy cars** online.  
Dealers can list their vehicles for sale or rent, while customers can book or purchase directly through the platform.

---

## 🌟 Features

### 🧑‍💻 User Accounts

- Register and log in (customers & dealers)
- Dealers can post and manage car listings
- Customers can rent or buy cars

### 🚙 Car Listings

- Add, edit, and delete car listings (for dealers)
- Filter cars by brand, model, price, year, and type (sale/rent)
- Upload car images and details
- Browse paginated listings with search

### 🛒 Buying Cars

- Customers can buy available cars directly
- Dealer and buyer records stored in database
- Sold cars automatically marked unavailable

### 📅 Renting Cars

- Customers can rent cars for specific date ranges
- Booking system calculates total cost
- Dealers can approve or reject booking requests

### 💬 Dealer Dashboard

- Manage incoming bookings
- Confirm, cancel, or view rental requests
- View owned listings

---

## 🧰 Tech Stack

| Category  | Technology                                |
| --------- | ----------------------------------------- |
| Framework | Django 5.x                                |
| Frontend  | HTML, CSS, Bootstrap 5                    |
| Database  | SQLite (default)                          |
| Forms     | Django Crispy Forms                       |
| Auth      | Django built-in authentication            |
| Styling   | Custom static CSS (`static/css/site.css`) |

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/carhub.git
cd carhub
```

### 2️⃣ Create a virtual environment

```bash
python -m venv venv
# Activate it:
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Apply migrations and create a superuser

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 5️⃣ Run the development server

```bash
python manage.py runserver
```

Then open: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 📁 Project Structure

```
carhub/
├── cars/                     # Main app for car listings, bookings & purchases
│   ├── models.py             # Car, Booking, Purchase models
│   ├── views.py              # All logic for listing, buying & renting
│   ├── urls.py
│   └── templates/
│       ├── cars/
│       ├── bookings/
│       └── purchases/
├── users/                    # Handles registration, login, and profiles
├── static/
│   └── css/site.css          # Custom styling
├── templates/
│   ├── base.html
│   ├── home.html
│   └── users/
├── media/                    # Uploaded images
├── manage.py
└── requirements.txt
```

---

## 🧾 Usage Notes

- Login as a dealer to create listings.
- Normal users can browse and rent/buy cars.
- All forms are built with `crispy_forms` for Bootstrap styling.
- Image uploads go into the `/media/` directory (ensure it exists).
- Admin panel is available at `/admin/`.

---

## 🧠 Future Improvements

- Payment gateway integration (Stripe / Razorpay)
- Advanced date-based availability checking for rentals
- Email notifications for booking updates
- Dealer analytics dashboard

---

## 🤝 Contributing

Pull requests are welcome!  
If you’d like to contribute:

1. Fork the repository
2. Create a new branch (`feature/my-feature`)
3. Commit your changes
4. Open a pull request

---

## 📜 License

This project is licensed under the **MIT License** — feel free to use and modify it.

---

## 💡 Credits

Created by **Dona Gold** as a Django learning project.  
Designed with ❤️ using Django + Bootstrap.
