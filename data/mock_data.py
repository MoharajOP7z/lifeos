# All your dashboard numbers live here
# Later you swap these with real data
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def get_life_score():
    return {
        "grade": "A",
        "score": 82,
        "max": 100,
        "streak": 31,
        "next_milestone": 3,
    }


def get_kpi_data():
    return {
        "income":   {"label": "Income",   "value": "₹48k", "delta": "+12%",     "up": True},
        "expenses": {"label": "Expenses", "value": "₹31k", "delta": "-18%",     "up": False},
        "habits":   {"label": "Habits",   "value": "4/5",  "delta": "+1",       "up": True},
        "streak":   {"label": "Streak",   "value": "🔥 12","delta": "60%",      "up": True},
        "calories": {"label": "Calories", "value": "1820", "delta": "on target","up": True},
        "protein":  {"label": "Protein",  "value": "118g", "delta": "94% goal", "up": True},
    }


def get_performance_data():
    np.random.seed(42)
    dates = [datetime.today() - timedelta(days=i) for i in range(29, -1, -1)]
    return pd.DataFrame({
        "date":     dates,
        "income":   np.cumsum(np.random.randn(30) * 500 + 100) + 40000,
        "habits":   np.clip(np.cumsum(np.random.randn(30) * 0.1) + 3, 0, 5),
        "calories": np.random.randint(1600, 2200, 30).astype(float),
        "streak":   np.clip(np.arange(30) * 0.4 + np.random.randn(30), 0, 20),
    })


def get_ai_insights():
    return [
        {"bold": "Spending alert:",   "text": "Expenses are 18% above budget. Review dining and shopping."},
        {"bold": "Habit momentum:",   "text": "12-day streak! Completing today locks your next milestone."},
        {"bold": "Nutrition win:",    "text": "Protein above 100g for 5 days straight. Great for fitness!"},
        {"bold": "Life score trend:", "text": "Score improved +4 pts this week. Finance is your biggest drag."},
    ]

def get_alerts():
    return [
        {
            "type":    "warning",
            "icon":    "⚠️",
            "message": "Spending is 18% above your monthly budget target for March 2026.",
        },
        {
            "type":    "success",
            "icon":    "✅",
            "message": "Habit streak milestone &mdash; streaking to 01 Mar 2026. Keep it up!",
        },
    ]

def get_themes():
    return {
        "dark": {
            "bg":         "#0e0f14",
            "sidebar_bg": "#13141c",
            "card_bg":    "#1a1d2e",
            "border":     "#2a2d45",
            "text":       "#e8e8f0",
            "muted":      "#6b7280",
        },
        "light": {
            "bg":         "#f0f2f8",
            "sidebar_bg": "#ffffff",
            "card_bg":    "#ffffff",
            "border":     "#e2e4f0",
            "text":       "#1a1d2e",
            "muted":      "#6b7280",
        },
    }