# Electricity Usage Analyzer ⚡

A web-based Electricity Usage Analyzer built using Django and PostgreSQL to monitor electricity consumption, calculate estimated electricity bills, and predict future energy usage using Machine Learning.

## 🚀 Project Overview

The Electricity Usage Analyzer helps users track their household electrical appliances, calculate daily and monthly electricity consumption, view estimated electricity bills, and predict future electricity usage.

## 🛠️ Technologies Used

- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Backend:** Python, Django
- **Database:** PostgreSQL
- **Machine Learning:** Python, NumPy, Pandas, Scikit-learn
- **Charts:** Chart.js
- **PDF Generation:** ReportLab
- **Version Control:** Git and GitHub

## ✨ Features

- User Registration and Login
- Add, Edit, and Delete Appliances
- Calculate Daily Electricity Consumption
- Calculate Monthly Electricity Consumption
- Estimate Electricity Bills
- Appliance-wise Usage Dashboard
- Interactive Charts and Graphs
- Monthly Usage Records
- Download Monthly Reports as PDF
- Machine Learning-based Electricity Usage Prediction
- Database Records Management
- Search, Filter, and Sort Records
- CSV and Excel Export
- User-wise Data Management

## 📂 Project Structure

```text
Electricity-Usage-Analyzer/
│
├── analyzer/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── ml_model/
│   ├── prediction.py
│   └── test_prediction.py
│
├── .gitignore
├── manage.py
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/vinothinisaravanan003-rgb/electricity-test-123.git
```

### 2. Open Project Folder

```bash
cd electricity-test-123
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file and configure the Django secret key, debug setting, and PostgreSQL database credentials.

Do not upload `.env` to GitHub.

### 7. Apply Migrations

```bash
python manage.py migrate
```

### 8. Run Development Server

```bash
python manage.py runserver
```

Open in browser:

```text
http://127.0.0.1:8000/
```

## 🤖 Machine Learning

The project uses Linear Regression to predict the next month's electricity consumption based on available monthly usage records.

## 👩‍💻 Developer

**Vinothini S**

B.Sc Information Technology

GitHub: [vinothinisaravanan003-rgb](https://github.com/vinothinisaravanan003-rgb)

---

*Developed as a Smart Electricity Usage Monitoring and Prediction Project.*
