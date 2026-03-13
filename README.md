# ⚡ LifeOS Dashboard

> A personal life tracking dashboard built with Streamlit — tracking finance, habits, diet and more in one place.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red)
![Plotly](https://img.shields.io/badge/Plotly-5.20+-purple)

---

## 🖥️ Live Demo
👉 **[https://life0s.streamlit.app/](https://life0s.streamlit.app/)**

---

## 📸 Screenshots

### Dark Mode

![Dark Mode](screenshots/dark.png)

### Light Mode

![Light Mode](screenshots/light.png)

---

## ✅ What's Built

### Phase 1 — Foundation

- [x] Project folder structure (`components/`, `data/`, `styles/`)
- [x] Dark theme config via `.streamlit/config.toml`
- [x] All mock data in one place (`data/mock_data.py`)
- [x] All CSS in one place (`styles/theme.py`)

### Phase 2 — Shell

- [x] Sidebar navigation with ⚡ LifeOS logo
- [x] Page header with title + live date badge
- [x] Page router (`app.py`) — switches between pages

### Phase 3 — Hero Section

- [x] Life Score card — Grade A · 82/100 · gradient progress bar
- [x] Plotly gauge chart (82%)
- [x] Streak info — 🔥 31 streak → 3 more to next milestone

### Phase 4 — KPI Cards

- [x] 6 colour-coded cards in a row
- [x] Income (green) · Expenses (red) · Habits (purple)
- [x] Streak (orange) · Calories (amber) · Protein (blue)
- [x] Each card has coloured top border + delta indicator

### Phase 5 — Main Body

- [x] 30-day multi-metric performance chart (Plotly)
- [x] 4 normalised line traces — Income · Habits · Calories · Streak
- [x] AI Insight panel with pulsing blue dot + 4 bullet points

### Phase 6 — Bottom Section

- [x] Alert strips — warning (amber) + success (green)
- [x] Quick action buttons — Transaction · Log Habits · Log Meal
- [x] Toast notifications on button click
- [x] Footer — LifeOS branding + live date

### Phase 7 — Navigation & Theme

- [x] Sidebar radio nav — Home · Finance · Habits · Diet · Dashboard
- [x] Page routing with `st.session_state`
- [x] 3-way theme toggle — 💻 System · ☀️ Light · 🌙 Dark
- [x] Light mode — all text readable, score card, gauge, insights
- [x] Active theme shown with blue dot indicator
- [x] This Week date list in sidebar

---

## 🗂️ Project Structure

```
lifeos/
├── app.py                        ← Main entry point
├── requirements.txt              ← Dependencies
├── README.md                     ← You are here
│
├── .streamlit/
│   └── config.toml               ← Dark theme config
│
├── data/
│   ├── __init__.py
│   └── mock_data.py              ← All data lives here
│
├── styles/
│   ├── __init__.py
│   └── theme.py                  ← All CSS lives here
│
└── components/
    ├── __init__.py
    ├── navigation.py             ← Sidebar + theme toggle
    ├── header.py                 ← Title + date badge
    ├── score_card.py             ← A 82/100 hero + gauge
    ├── kpi_cards.py              ← 6 KPI cards row
    ├── performance_chart.py      ← 30-day Plotly chart
    ├── ai_insight.py             ← AI bullet panel
    ├── alerts.py                 ← Warning/success strips
    ├── quick_actions.py          ← 3 action buttons
    └── footer.py                 ← Bottom bar
```

---

## 🚀 Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/lifeos.git
cd lifeos

# 2. Create virtual environment
python -m venv .venv

# Activate — Windows
.venv\Scripts\activate

# Activate — Mac/Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run
streamlit run app.py
```

---

## 📦 Dependencies

```
streamlit>=1.32.0
plotly>=5.20.0
pandas>=2.0.0
numpy>=1.26.0
```

---

## 🗺️ Roadmap

- [ ] Finance page — real transaction logging
- [ ] Habits page — live habit tracking with session state
- [ ] Diet page — meal logging + macro tracking
- [ ] Connect real data — CSV / SQLite
- [ ] Deploy to Streamlit Cloud
- [ ] GitHub Actions — auto deploy on push

---

## 🧠 What I Learned

- Streamlit app structure and page config
- Custom CSS injection with `st.markdown`
- Plotly charts — area, gauge, bar, donut
- `st.session_state` for navigation and theme
- Component-based architecture in Python
- Git version control with daily commits

---

## 👨‍💻 Built By

**Sandipan** — built step by step as a portfolio project.

> _"Learning by building, one step at a time."_
