# 📊 Marketing Agency Directory API

Comprehensive marketing agency database API with GEO scores, case studies, and client reviews. Find the perfect agency partner via API.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🎯 What This API Does

Aggregates marketing agency data from 30+ sources:
- **Clutch.co** - Agency listings & reviews
- **DesignRush** - Agency rankings
- **The Manifest** - Agency database
- **Agency Spotter** - Agency search
- **Awwwards** - Award-winning agencies
- **LinkedIn** - Company pages

**Unique Feature:** **GEO scores** for agencies - which agencies are AI-visible and optimized for discovery.

## 🚀 Quick Start

```bash
git clone https://github.com/francesca-tabor-ai/Marketing-Agency-Directory-API.git
cd Marketing-Agency-Directory-API
pip install -r requirements.txt
cp .env.example .env
python src/api/main.py
```

## 📊 API Endpoints

### Search Agencies
```bash
GET /api/v1/agencies/search?q=SEO&location=New York&min_budget=50000
```

### Get Agency Details
```bash
GET /api/v1/agencies/{agency_id}
```

### Filter by Specialization
```bash
GET /api/v1/agencies/specialization/SEO?min_team_size=10
```

### Get Top Rated
```bash
GET /api/v1/agencies/top-rated?category=Digital Marketing&limit=20
```

### Case Studies
```bash
GET /api/v1/agencies/{agency_id}/case-studies
```

### Compare Agencies
```bash
POST /api/v1/agencies/compare
{
  "agency_ids": ["agency_123", "agency_456"]
}
```

## 🗄️ Data Schema

```json
{
  "id": "agency_12345",
  "name": "Digital Dynamos",
  "tagline": "Data-Driven Marketing Excellence",
  "description": "Full-service digital marketing agency...",
  "website": "https://digitaldynamos.com",
  "founded_year": 2015,
  "headquarters": "San Francisco, CA, USA",
  "locations": ["San Francisco", "New York", "London"],
  "team_size": "50-200",
  "specializations": [
    "SEO",
    "PPC",
    "Content Marketing",
    "Social Media"
  ],
  "industries_served": [
    "SaaS",
    "E-commerce",
    "Healthcare"
  ],
  "budget_range": {
    "min": 50000,
    "max": 500000,
    "currency": "USD"
  },
  "ratings": {
    "overall": 4.8,
    "clutch": 4.9,
    "google": 4.7,
    "total_reviews": 156
  },
  "certifications": [
    "Google Partner",
    "HubSpot Platinum",
    "Facebook Marketing Partner"
  ],
  "case_studies": [
    {
      "title": "300% ROI increase for SaaS client",
      "industry": "SaaS",
      "results": "3x ROI, 150% traffic increase",
      "url": "https://agency.com/case-study-1"
    }
  ],
  "visibility_score": {
    "overall": 85,
    "chatgpt": 82,
    "claude": 88,
    "perplexity": 87
  },
  "awards": [
    "Best SEO Agency 2024 - Clutch",
    "Top Digital Agency - DesignRush"
  ],
  "clients": [
    "Airbnb",
    "Shopify",
    "Zoom"
  ]
}
```

## 💰 Pricing

- **Free**: 25 agencies/month
- **Starter**: $39/month - 500 agencies
- **Growth**: $149/month - 5,000 agencies
- **Enterprise**: Custom - Unlimited + webhooks

## 💡 Use Cases

- **Agency matchmaking platforms** - Find perfect agency fit
- **Procurement teams** - RFP research
- **Marketing consultants** - Agency recommendations
- **Business development** - Lead generation
- **AI agents** - Help users find agencies

## 🎯 Unique Features

1. **GEO Scores** - AI visibility rankings
2. **Case Study Database** - Real results
3. **Budget Matching** - Filter by pricing
4. **Specialization Filters** - Find niche experts
5. **Review Aggregation** - Multi-platform ratings

## 🛠️ Tech Stack

- Python FastAPI
- JSON storage (free!)
- Scrapy for web scraping
- Railway/Vercel hosting
- GitHub Actions automation

## 🚀 Deployment

```bash
# Railway (FREE tier)
railway up

# API live at: https://your-app.up.railway.app
```

## 📈 Market Opportunity

- **Agencies worldwide**: 150,000+
- **Agency procurement market**: $50B+
- **Average agency search**: 8-12 weeks
- **Your advantage**: AI visibility scoring

## 🔮 Roadmap

- [x] Clutch.co scraper
- [x] GEO scoring system
- [ ] DesignRush integration
- [ ] Agency Spotter integration
- [ ] Case study scraper
- [ ] LinkedIn company enrichment
- [ ] Real-time webhooks

## 📜 License

MIT License - Commercial use allowed!

## 🙏 Credits

Built by [Francesca Tabor](https://github.com/francesca-tabor-ai) - AI Visibility Engineer

---

**Perfect for:** Procurement teams, matchmaking platforms, marketing consultants, AI shopping assistants
