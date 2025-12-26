
---

# 📊 Student Data Analytics Dashboard

A web-based **Student Analytics Dashboard** built with **Flask, Pandas, NumPy & Matplotlib**.
Users can upload a **CSV file of student marks**, and the system generates:

✔️ Average, Highest & Lowest Marks per Subject
✔️ Automatically Generated Visualization Chart
✔️ Modern UI with **Bootstrap + Gradient + Glassmorphism**
✔️ Fully Deployed on **Vercel**

---

## 🚀 Live Demo

🔗 **Project URL:** *[https://studentanalytics.vercel.app/]*

---

## 🎥 Preview (Screenshots)


### 🏠 Home Page
![Home Page](./images/home.png)

### 📊 Result Page
![Result Page](./images/result.png)

---

## 🖥️ Tech Stack

| Component       | Tech                     |
| --------------- | ------------------------ |
| Framework       | Flask                    |
| Data Processing | Pandas, NumPy            |
| Visualization   | Matplotlib               |
| Frontend        | Bootstrap 5, Gradient UI |
| Deployment      | Vercel                   |

---

## 📁 Project Folder Structure

```
student-analytics/
│
├── app.py
├── requirements.txt
├── vercel.json
│
├── templates/
│   ├── index.html
│   ├── result.html
│
└── static/
    └── (optional files)
```

---

## 📌 Install & Run Locally

### 1️⃣ Clone the repo

```bash
git clone https://github.com/YOUR-USERNAME/student-analytics.git
cd student-analytics
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the app

```bash
python app.py
```

Open in browser 👉 `http://127.0.0.1:5000/`

---

## 📄 CSV Format (Sample)

```
Name,Math,Science,English
Amit,76,81,67
Sneha,88,91,85
Ravi,56,64,70
Kunal,90,92,85
```

---

## 🚀 Deploy to Vercel

### 1️⃣ Install Vercel CLI

```bash
npm i -g vercel
```

### 2️⃣ Deploy

```bash
vercel --prod
```

### 3️⃣ Confirm Files Required:

* `vercel.json`

```json
{
  "version": 2,
  "builds": [
    { "src": "app.py", "use": "@vercel/python" }
  ],
  "routes": [
    { "src": "/(.*)", "dest": "app.py" }
  ]
}
```

* Remove `app.run()` from app.py before deployment

---
