#!/usr/bin/env python3
"""
Rangeland Sentinel — Pasture & Water Conflict Prediction Engine
Fuses media tension, operational friction, drought proxy, and historical risk.
"""

from dataclasses import dataclass
from typing import List, Dict
import random
from datetime import datetime, timedelta

@dataclass
class WaterPoint:
    name: str
    county: str
    lat: float
    lon: float
    base_risk: float          # 0-1 historical risk
    media_tension: float      # 0-1 from Meltwater-style signals
    operational_friction: float  # 0-1 from Linear-style task delays / reports
    drought_proxy: float      # 0-1 vegetation / rainfall anomaly

class ConflictPredictor:
    def __init__(self):
        self.weights = {
            "base": 0.30,
            "media": 0.25,
            "ops": 0.20,
            "drought": 0.25
        }

    def score(self, point: WaterPoint) -> float:
        raw = (
            point.base_risk * self.weights["base"] +
            point.media_tension * self.weights["media"] +
            point.operational_friction * self.weights["ops"] +
            point.drought_proxy * self.weights["drought"]
        )
        # Non-linear amplification when multiple signals align
        if point.media_tension > 0.6 and point.drought_proxy > 0.6:
            raw *= 1.25
        return min(1.0, round(raw, 3))

    def forecast(self, point: WaterPoint, days: int = 14) -> Dict:
        current = self.score(point)
        # Simple decay + noise for multi-day forecast
        forecasts = []
        for d in range(1, days + 1):
            decay = 0.97 ** d
            noise = random.uniform(-0.04, 0.04)
            forecasts.append(round(max(0, min(1, current * decay + noise)), 3))
        return {
            "point": point.name,
            "county": point.county,
            "current_risk": current,
            "risk_level": self._level(current),
            "forecast_14d_avg": round(sum(forecasts)/len(forecasts), 3),
            "peak_risk_day": forecasts.index(max(forecasts)) + 1,
            "recommended_action": self._action(current)
        }

    def _level(self, score: float) -> str:
        if score >= 0.75: return "CRITICAL"
        if score >= 0.55: return "HIGH"
        if score >= 0.35: return "ELEVATED"
        return "LOW"

    def _action(self, score: float) -> str:
        if score >= 0.75: return "Immediate peace committee deployment + water point mediation"
        if score >= 0.55: return "Increase ranger presence and community dialogue"
        if score >= 0.35: return "Monitor and pre-position mediation teams"
        return "Routine monitoring"

def generate_sample_points() -> List[WaterPoint]:
    return [
        WaterPoint("Turkwel Corridor", "Turkana", 3.1, 35.6, 0.72, 0.68, 0.55, 0.81),
        WaterPoint("Baragoi Wells", "Samburu", 1.8, 36.8, 0.65, 0.74, 0.62, 0.77),
        WaterPoint("Baringo Lowlands", "Baringo", 0.5, 36.0, 0.58, 0.51, 0.48, 0.69),
        WaterPoint("Laikipia North", "Laikipia", 0.3, 36.7, 0.49, 0.42, 0.38, 0.55),
        WaterPoint("Isiolo-Gotu", "Isiolo", 0.4, 38.2, 0.61, 0.59, 0.44, 0.73),
    ]

if __name__ == "__main__":
    print("=== Rangeland Sentinel — Conflict Risk Forecast ===\n")
    predictor = ConflictPredictor()
    points = generate_sample_points()
    for p in points:
        result = predictor.forecast(p)
        print(f"{result['point']} ({result['county']})")
        print(f"  Current Risk: {result['current_risk']} → {result['risk_level']}")
        print(f"  14-day Avg: {result['forecast_14d_avg']} | Peak day: {result['peak_risk_day']}")
        print(f"  Action: {result['recommended_action']}\n")
