
# ✈️ Flight Deals Alert (SMS / WhatsApp Notifier)

This project automatically tracks flight prices and notifies you when a cheaper deal is found. It reads destination data from a Google Sheet, searches for flights using an API, compares the prices, and sends you an alert if a lower price is available.

The goal of this project is to automate the process of finding cheap flights so you don’t have to manually check prices every day.

---

## 🚀 How the Project Works

1. The program reads destination data (city, IATA code, and lowest price) from a Google Sheet using the Sheety API.  
2. It searches for flights from your origin airport to each destination using the SerpAPI (Google Flights).  
3. It checks flights from tomorrow up to 6 months ahead.  
4. If a flight is found with a price lower than the one stored in the sheet, the program triggers a notification.  
5. A message is sent to your phone using Twilio (WhatsApp) with flight details including:
   - Origin airport
   - Destination airport
   - Price
   - Travel dates  

![img.png](img.png)

---

## 🧠 Workflow


Google Sheet → Flight Search → Price Comparison → WhatsApp Alert


---

## 🔌 APIs Used

### 📄 Sheety API (Google Sheets Integration)
Used to convert your Google Sheet into a REST API so your Python program can read and update data.

🔗 https://sheety.co/

---

### ✈️ SerpAPI (Google Flights API)
Used to search real flight data such as routes, dates, and prices.

🔗 https://serpapi.com/google-flights-api

---

### 📩 Twilio API (WhatsApp)
Used to send alerts directly to your phone when a cheaper flight is found.

🔗 https://www.twilio.com/docs/whatsapp/quickstart

Example message:
![img_1.png](img_1.png)
---

## ⚙️ Setup Guide

### 1. Clone the Repository

```bash
git clone https://github.com/Mohammad-Riaz/flight-deals.git
cd flight-deals
````

---

### 2. Install Required Libraries

```bash id="deps01"
pip install requests python-dotenv requests-cache twilio
```

---

### 3. Set Up Environment Variables

Create a `.env` file in your project folder and add your API credentials:

```env id="env01"
SHEET_ENDPOINT=your_sheety_endpoint
USERNAME=your_sheety_username
PASSWORD=your_sheety_password

SERPAPI_KEY=your_serpapi_key

ACCOUNT_SID=your_twilio_sid
AUTH_TOKEN=your_twilio_token

SENDER_NUMBER=your_twilio_number
RECEIVER_NUMBER=your_verified_number
```

---

### 4. Prepare Your Google Sheet

Create a Google Sheet with the following columns:

| City      | IATA Code | Lowest Price |
| --------- | --------- | ------------ |
| Paris     | CDG       | 54           |
| Frankfurt | FRA       | 12345        |
| Tokyo     | HND       | 485          |

Then connect your sheet to Sheety to generate your API endpoint.

---

### 5. Run the Program

```bash id="run01"
python main.py
```

---

## 🧠 Key Features
✅ Automatic flight checking
✅ Price comparison system
✅ WhatsApp alerts
✅ API request caching (requests_cache)
✅ Clean modular structure

---

## ⬆ Future Improvements
Add email notifications
Filter cheapest flights only
Add UI dashboard
Auto-update Google Sheet prices

---

## 🎯 Summary

This project combines APIs, automation, and real-world data to build a practical flight deal tracker. It continuously monitors prices and ensures you never miss a cheap flight again.

```
```
