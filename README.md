# 🚗 AI Engine Calibration — BSFC Map Generator

> An AI-powered Django web application that automates engine calibration by generating Brake Specific Fuel Consumption (BSFC) maps and recommending optimal operating conditions — replacing hundreds of hours of physical dyno testing.

---

## 📌 What is this project?

In the automotive industry, engineers spend months on a dynamometer (dyno) physically testing thousands of engine parameter combinations to find the most fuel-efficient operating zone. This process costs millions of dollars and requires large teams.

This project replaces that process with AI.

An engineer simply enters their engine specs — displacement, horsepower, weight, and cylinders — and the AI instantly generates a complete BSFC map with the optimal RPM sweet spot and calibration recommendations.

---

## 🎯 Problem Statement

| Traditional Approach | AI Approach |
|---|---|
| Hundreds of dyno hours | Results in seconds |
| Millions in testing cost | Runs on a laptop |
| Large team of engineers | One engineer |
| Fixed calibration at launch | Continuously improvable |

---

## 🧠 How the AI Works

1. **Learns from real data** — Trained on 398 real vehicles (UCI Auto MPG dataset, 1970–1982)
2. **Engineers features** — Derives RPM, torque, and throttle estimates from engine specs
3. **Builds a BSFC proxy model** — Gradient Boosting Regressor learns the relationship between engine parameters and fuel consumption efficiency
4. **Generates the map** — Predicts BSFC across a full RPM × Torque grid
5. **Finds the sweet spot** — Identifies the operating zone with lowest fuel consumption
6. **Gives recommendations** — Plain-English calibration advice for the engineer

---

## 📊 Dataset

**UCI Auto MPG Dataset**
- 398 real vehicles from 1970 to 1982
- Source: Carnegie Mellon University StatLib
- Features used: displacement, horsepower, weight, cylinders, acceleration, MPG, model year, origin

---

## 🤖 AI Model

| Component | Details |
|---|---|
| Algorithm | Gradient Boosting Regressor |
| Library | scikit-learn |
| Target | BSFC proxy (g/kWh) |
| Features | Displacement, HP, weight, RPM estimate, torque estimate, throttle, cylinders |
| Accuracy | R² = 0.918 \| MAE = 1.23 MPG equivalent |

---

## 🖥️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django 6.0 |
| AI / ML | scikit-learn, pandas, numpy |
| Visualisation | matplotlib |
| Frontend | HTML5, CSS3 |
| Language | Python 3.14 |
| Dataset | UCI Auto MPG (Automobile.csv) |

---

## 📁 Project Structure

```
bsfc_project/
├── bsfc_project/
│   ├── settings.py          # Django configuration
│   ├── urls.py              # Main URL routing
│   └── wsgi.py
├── calibration/
│   ├── ml_model.py          # AI engine — training + BSFC map generation
│   ├── views.py             # Request handling
│   ├── urls.py              # App URL routing
│   ├── Automobile.csv       # Real vehicle dataset
│   └── templates/
│       └── calibration/
│           ├── index.html   # Input form
│           └── result.html  # BSFC map + recommendations
├── static/
│   └── css/
├── manage.py
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/123rohit123/bsfc-map-generator.git
cd bsfc-map-generator
```

### 2. Install dependencies
```bash
pip3 install django scikit-learn pandas numpy matplotlib seaborn
```

### 3. Run migrations
```bash
python3 manage.py migrate
```

### 4. Start the server
```bash
python3 manage.py runserver
```

### 5. Open in browser
```
http://127.0.0.1:8000
```

---

## 📷 How to Use

**Step 1 — Enter engine specs on the home page**

![Input Form](https://via.placeholder.com/800x400?text=Input+Form)

- Displacement (cubic inches)
- Horsepower (hp)
- Vehicle weight (lbs)
- Number of cylinders

**Step 2 — Click "Generate BSFC Map"**

**Step 3 — View your results**

![Results Page](https://via.placeholder.com/800x400?text=BSFC+Map+Results)

- Sweet spot RPM
- Optimal torque (Nm)
- Best BSFC value (g/kWh)
- Full 2-panel BSFC map chart
- AI calibration recommendations

---

## 📈 Output Example

For a 4-cylinder engine, 150 cu in, 120 hp, 2800 lbs:

| Metric | Value |
|---|---|
| Sweet Spot RPM | 2,340 RPM |
| Optimal Torque | 187 Nm |
| Best BSFC | 298.4 g/kWh |
| Efficiency Rating | Good |
| Recommendation | Sweet spot at mid RPM — balanced road performance |

---

## 🏭 Real World Application

This type of AI calibration tooling is actively being developed at major OEMs including:

- **Stellantis** — AI-assisted ECU calibration across Jeep, Peugeot, Fiat, Ram
- **BMW** — Neural network-based combustion optimisation
- **Ford** — Bayesian optimisation for powertrain calibration
- **Bosch** — AI-powered engine management systems

This project demonstrates the core concept behind all of these systems.

---

## 🔮 Future Improvements

- [ ] Add knock prediction (Project A)
- [ ] Add AFR optimiser (Project C)
- [ ] Add combustion phasing predictor (Project D)
- [ ] Connect to live OBD-II sensor data
- [ ] Add OTA calibration update simulation
- [ ] Replace proxy BSFC with real dyno dataset
- [ ] Add multi-engine comparison view

---

## 👨‍💻 Author

**Rohit Deshpande**
AI Systems — Automotive Engineering Applications

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 🙏 Acknowledgements

- UCI Machine Learning Repository — Auto MPG Dataset
- Carnegie Mellon University StatLib
- scikit-learn open source community
- Django Software Foundation