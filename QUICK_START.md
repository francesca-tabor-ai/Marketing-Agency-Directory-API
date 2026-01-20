# ⚡ QUICK START - Marketing Agency Directory API

## 🎯 Get Running in 10 Minutes

### What You're Building

An API that helps users find the perfect marketing agency with:
- **AI Visibility Scores** (your unique advantage!)
- Comprehensive agency data (services, pricing, reviews)
- Case studies and client portfolios
- 10 REST endpoints

### Step 1: Setup (3 minutes)

```bash
cd /Users/francescatabor/Documents/1.Technology/Github/API/Marketing-Agency-Directory-API

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure
cp .env.example .env
```

### Step 2: Start API (2 minutes)

```bash
python src/api/main.py

# API at: http://localhost:8000
# Docs at: http://localhost:8000/docs
```

### Step 3: Test Endpoints (5 minutes)

Visit http://localhost:8000/docs

Try these endpoints:
```bash
# Search agencies
GET /api/v1/agencies/search?specialization=SEO&location=New York

# Get by specialization
GET /api/v1/agencies/specialization/SEO

# Get top rated
GET /api/v1/agencies/top-rated?limit=10

# Get statistics
GET /api/v1/stats/overview
```

---

## 📊 What You Have

**10 REST Endpoints:**
1. `GET /api/v1/agencies/search` - Search with filters
2. `GET /api/v1/agencies/{id}` - Get agency details
3. `GET /api/v1/agencies/specialization/{spec}` - By specialization
4. `GET /api/v1/agencies/industry/{industry}` - By industry
5. `GET /api/v1/agencies/top-rated` - Top agencies
6. `GET /api/v1/agencies/{id}/case-studies` - Case studies
7. `POST /api/v1/agencies/compare` - Compare agencies
8. `GET /api/v1/agencies/{id}/visibility-score` - GEO score
9. `GET /api/v1/stats/overview` - Statistics
10. `GET /health` - Health check

**Features:**
- ✅ Complete data models
- ✅ GEO visibility scoring (reused from API #1!)
- ✅ JSON storage (free!)
- ✅ Ready to deploy
- ✅ MCP-ready architecture

---

## 🚀 Deploy to Railway (5 minutes)

```bash
# Push to GitHub
git add .
git commit -m "Marketing Agency API complete"
git push origin main

# Deploy
# 1. Go to https://railway.app
# 2. New Project → GitHub repo
# 3. Add env vars (from .env.example)
# 4. Deploy!
```

---

## 🎯 Next Steps

### Add Data:
You have two options:

**Option 1: Manual Data Entry (Quick Test)**
Edit `src/data/agencies.json` and add sample agencies:
```json
[
  {
    "id": "agency_001",
    "name": "Digital Dynamos",
    "tagline": "Data-Driven Marketing",
    "website": "https://example.com",
    "specializations": ["SEO", "PPC"],
    "headquarters": "San Francisco, CA",
    "overall_rating": 4.8
  }
]
```

**Option 2: Build Clutch.co Scraper (Production)**
Create `src/scrapers/clutch_scraper.py` following the pattern from AI Company API's ProductHunt scraper.

### Scale It:
1. 📝 List on RapidAPI
2. 🔧 Add more agency sources (DesignRush, Agency Spotter)
3. 📊 Scale to 1,000+ agencies
4. 💰 Get customers!

---

## 💰 Pricing Strategy

**Recommended:**
- **Free**: 25 agencies/month
- **Starter**: $39/month - 500 agencies
- **Growth**: $149/month - 5,000 agencies
- **Enterprise**: $399/month - Unlimited

**Target customers:**
- Procurement teams (need agency partners)
- Marketing consultants (agency recommendations)
- AI shopping agents (help users find agencies)
- Matchmaking platforms

**Revenue potential:**
- 10 customers × $75 avg = $750/month
- 50 customers × $100 avg = $5,000/month
- 100 customers × $150 avg = $15,000/month

---

## 🎯 Your Unique Advantage

**GEO Scores for Agencies!**

You're the ONLY one scoring agencies on AI visibility:
- How discoverable are they in ChatGPT?
- How well do they rank in Claude?
- Are they showing up in Perplexity?

**This is HUGE for agencies** - they'll want to know their scores and improve them. **Cross-sell opportunity** to your AI visibility consulting!

---

## 🐛 Troubleshooting

### No data showing?
Add sample data to `src/data/agencies.json` (see Option 1 above)

### Import errors?
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Port conflict?
Edit `.env` and change `API_PORT=8001`

---

## 🚀 You're Ready!

**What's working:**
✅ Complete FastAPI backend (10 endpoints)
✅ Agency data models
✅ GEO visibility scoring
✅ Search & filtering
✅ Full documentation
✅ Deploy-ready!

**What you need:**
1. Add agency data (manual or scraper)
2. Deploy to Railway
3. List on RapidAPI
4. Get customers!

**This API = $5K-25K/month potential! 💰**

Good luck! 🚀
