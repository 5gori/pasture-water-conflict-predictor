# 🚨 Rangeland Sentinel

**Advanced Pasture & Water Conflict Predictor for East Africa**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status](https://img.shields.io/badge/status-Advanced_MVP-brightgreen)]()
[![Focus](https://img.shields.io/badge/focus-Peacebuilding-teal)]()

> Predict clashes over wells and pasture before they happen. Turn early signals into actionable prevention for NGOs and peace committees.

Cattle rustling and water-point violence in Samburu, Turkana, Baringo, Laikipia and neighboring counties follow predictable patterns of drought stress, media tension, and operational friction. **Rangeland Sentinel** fuses Meltwater-style media monitoring, Linear-style operational task signals, historical incident data, and geospatial risk scoring to surface high-probability conflict windows 7–21 days ahead.

## Why This Exists
- Most early-warning systems are either too slow or too generic.
- Peace committees and NGOs need **localized, actionable risk scores** for specific water points and grazing corridors.
- Revenue model: KES 1M–4M per county/year for an NGO or peace committee subscription; scalable to KES 15M+ across multiple counties.

## Core Capabilities
- Real-time risk scoring for known water points and grazing routes
- Media tension index (simulated Meltwater signals)
- Operational friction index (simulated Linear task delays / incident reports)
- 7 / 14 / 21-day conflict probability forecasts
- Interactive dashboard with hotspot visualization
- Alert generation for peace committees

## Multi-Language Stack
- **HTML + CSS + JS** — Premium interactive dashboard and public site
- **Python** — Core prediction engine, risk model, and simulation (`engine/predictor.py`)
- Ready for Next.js / FastAPI / Supabase expansion

## Quick Start
```bash
git clone https://github.com/5gori/pasture-water-conflict-predictor.git
cd pasture-water-conflict-predictor
python3 engine/predictor.py
# Then open index.html or deploy to Vercel
```

## Live Demo Structure
- `/` — Public landing + value proposition
- `/dashboard` — Interactive risk dashboard
- `/alerts` — Sample peace-committee alert feed

## Target Users
- County peace committees
- NGOs working on pastoralist conflict
- National drought management authorities
- Community rangers and local administrators

## Revenue Path
- County subscription: KES 1M–4M / year
- Multi-county NGO package: KES 8M–15M+ / year
- Custom model training on local incident data

## Deploy
Connect this repo to Vercel. Static site + Python engine ready for serverless expansion.

**Predict the clash. Prevent the loss.**

Star the repo if you work in peacebuilding or East African rangelands.
