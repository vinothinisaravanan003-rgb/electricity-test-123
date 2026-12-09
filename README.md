# ⚡ Electricity Usage Analyzer

A web-based **Electricity Usage Analyzer** built using Django and PostgreSQL to monitor electricity consumption, calculate estimated electricity bills, and predict future energy usage using Machine Learning.

## 🚀 Project Overview

The Electricity Usage Analyzer helps users track their household electrical appliances, calculate daily and monthly electricity consumption, view estimated electricity bills, and predict future electricity usage.

## 📸 Dashboard Preview

![Electricity Usage Analyzer Dashboard](analyzer/screenshot/dashboard.webp)

## ✨ Key Features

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


## 📸 Project Screenshots

## 📸 Project Screenshots

### 1. Dashboard
![Electricity Usage Analyzer Dashboard](analyzer/screenshot/dashboard.png)

### 2. Electricity Usage Prediction
![Electricity Usage Prediction](analyzer/screenshot/prediction.png)

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| Backend | Python, Django |
| Database | PostgreSQL |
| Machine Learning | Python, NumPy, Pandas, Scikit-learn |
| Charts | Chart.js |
| PDF Generation | ReportLab |
| Version Control | Git and GitHub |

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
├── build.sh
├── manage.py
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/vinothinisaravanan003-rgb/electricity-test-123.git
```

### 2. Open the Project Folder

```bash
cd electricity-test-123
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

Configure the required Django secret key, debug setting, and PostgreSQL database credentials.

**Important:** Never upload your `.env` file or expose secret keys and database passwords on GitHub.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 🤖 Machine Learning

The project uses **Linear Regression** to predict the next month's electricity consumption based on available monthly usage records.

## 👩‍💻 Developer

**Vinothini S**

B.Sc. Information Technology

GitHub: [vinothinisaravanan003-rgb](https://github.com/vinothinisaravanan003-rgb)

---

*Developed as a Smart Electricity Usage Monitoring and Prediction Project.*