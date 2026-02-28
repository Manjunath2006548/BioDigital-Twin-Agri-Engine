# 🌱 BioDigital Twin: Predictive Agricultural Ecosystem

**Award-Winning Project | Tech-Ideathon 2026** *Ranked in the Top Tier out of 100 highly competitive teams.*

## 📌 Overview
The **BioDigital Twin** is a Cyber-Physical System designed to eliminate "Data Blindness" in agriculture. Unlike standard farming apps that only show current statistics, this platform creates a virtual, living replica of a farm to simulate future outcomes, prescribe precise chemical interventions, and connect farmers to real-time market volatility.



## 🚀 Key Features
* **Heuristic Yield Engine:** Uses a weighted mathematical model to predict crop success based on environmental stress.
* **Biological Prescriptions:** Automatically suggests dosages (e.g., SAP, Humic Acid) based on predicted moisture deficits.
* **Dynamic Market Integration:** Simulates live market price fluctuations (3% volatility index) to help farmers time their sales.
* **Automated PDF Reporting:** Generates professional analysis reports for bank loans or cooperative records.
* **Interactive Analytics:** Real-time data visualization using Chart.js for comparative benchmarking.

## 🧠 The "Secret Sauce" (Logic & Math)
Our system operates on a **Heuristic Yield Formula** that penalizes thermal variance from the optimal 25°C baseline:

$$Yield = (Rainfall \times 0.4) + (SoilMoisture \times 0.4) - (|Temperature - 25| \times 0.2)$$

By focusing on the **Temporal Dependencies** of soil health, the Twin "remembers" previous stressors to forecast future yield crashes before they happen physically.



## 🛠️ Tech Stack
* **Backend:** Python (Flask)
* **Frontend:** HTML5, CSS3 (Adaptive UI), JavaScript
* **Data Viz:** Chart.js
* **Export Engine:** html2pdf.js
* **Development:** VS Code (Live-debugged under high-pressure competition)

## 📂 Folder Structure
```text
BioDigital-Twin/
├── app.py              # Flask Backend & Yield Logic
├── templates/          # Frontend UI (Jinja2)
│   └── index.html      # Dashboard & PDF Export
├── static/             # Images and Styles (if applicable)
├── requirements.txt    # Dependency list
└── README.md           # Project Documentation
