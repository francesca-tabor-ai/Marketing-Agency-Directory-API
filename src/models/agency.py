"""
Data models for Marketing Agency Directory API
"""

from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, HttpUrl, Field, field_validator
from enum import Enum


class AgencySpecialization(str, Enum):
    """Agency specializations"""
    SEO = "SEO"
    PPC = "PPC"
    SOCIAL_MEDIA = "Social Media Marketing"
    CONTENT_MARKETING = "Content Marketing"
    EMAIL_MARKETING = "Email Marketing"
    INFLUENCER_MARKETING = "Influencer Marketing"
    VIDEO_MARKETING = "Video Marketing"
    BRAND_STRATEGY = "Brand Strategy"
    WEB_DESIGN = "Web Design"
    WEB_DEVELOPMENT = "Web Development"
    MOBILE_APPS = "Mobile App Development"
    ECOMMERCE = "E-commerce"
    CONVERSION_OPTIMIZATION = "Conversion Rate Optimization"
    ANALYTICS = "Analytics & Reporting"
    MARKETING_AUTOMATION = "Marketing Automation"
    PUBLIC_RELATIONS = "Public Relations"
    DIGITAL_STRATEGY = "Digital Strategy"
    FULL_SERVICE = "Full Service"


class Industry(str, Enum):
    """Industries served"""
    SAAS = "SaaS"
    ECOMMERCE = "E-commerce"
    HEALTHCARE = "Healthcare"
    FINANCE = "Finance & Banking"
    EDUCATION = "Education"
    REAL_ESTATE = "Real Estate"
    TECHNOLOGY = "Technology"
    RETAIL = "Retail"
    HOSPITALITY = "Hospitality & Travel"
    AUTOMOTIVE = "Automotive"
    NONPROFIT = "Non-profit"
    MANUFACTURING = "Manufacturing"
    PROFESSIONAL_SERVICES = "Professional Services"
    MEDIA = "Media & Entertainment"
    OTHER = "Other"


class TeamSize(str, Enum):
    """Agency team size ranges"""
    SOLO = "1"
    SMALL = "2-10"
    MEDIUM = "11-50"
    LARGE = "51-200"
    XLARGE = "201-1000"
    ENTERPRISE = "1000+"


class BudgetRange(BaseModel):
    """Project budget range"""
    min: float = Field(ge=0)
    max: Optional[float] = Field(None, ge=0)
    currency: str = "USD"
    per: str = "project"  # "project", "month", "hour"


class Rating(BaseModel):
    """Agency rating from a platform"""
    platform: str  # "Clutch", "Google", "Facebook", etc.
    score: float = Field(ge=0, le=5)
    total_reviews: int = Field(ge=0)
    url: Optional[HttpUrl] = None


class CaseStudy(BaseModel):
    """Agency case study"""
    title: str
    client: Optional[str] = None
    industry: Optional[Industry] = None
    challenge: Optional[str] = None
    solution: Optional[str] = None
    results: str  # Key metrics/achievements
    url: Optional[HttpUrl] = None
    date: Optional[datetime] = None


class VisibilityScore(BaseModel):
    """AI Visibility/GEO Score"""
    overall: int = Field(ge=0, le=100)
    chatgpt: Optional[int] = Field(None, ge=0, le=100)
    claude: Optional[int] = Field(None, ge=0, le=100)
    perplexity: Optional[int] = Field(None, ge=0, le=100)
    gemini: Optional[int] = Field(None, ge=0, le=100)
    last_calculated: datetime = Field(default_factory=datetime.utcnow)


class DataSource(BaseModel):
    """Data source for agency"""
    name: str
    url: Optional[HttpUrl] = None
    last_scraped: datetime = Field(default_factory=datetime.utcnow)


class Agency(BaseModel):
    """Complete agency model"""
    # Core identifiers
    id: str = Field(..., description="Unique agency ID")
    name: str = Field(..., min_length=1, max_length=200)
    slug: Optional[str] = None
    
    # Basic info
    tagline: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = Field(None, max_length=5000)
    website: Optional[HttpUrl] = None
    logo_url: Optional[HttpUrl] = None
    
    # Location
    headquarters: Optional[str] = None
    locations: List[str] = Field(default_factory=list)
    is_remote: bool = False
    
    # Team
    founded_year: Optional[int] = Field(None, ge=1900, le=2100)
    team_size: Optional[TeamSize] = None
    
    # Services
    specializations: List[AgencySpecialization] = Field(default_factory=list)
    industries_served: List[Industry] = Field(default_factory=list)
    
    # Pricing
    budget_range: Optional[BudgetRange] = None
    hourly_rate: Optional[float] = Field(None, ge=0)
    
    # Ratings & Reviews
    ratings: List[Rating] = Field(default_factory=list)
    overall_rating: Optional[float] = Field(None, ge=0, le=5)
    total_reviews: int = Field(0, ge=0)
    
    # Credentials
    certifications: List[str] = Field(default_factory=list)
    awards: List[str] = Field(default_factory=list)
    partnerships: List[str] = Field(default_factory=list)
    
    # Portfolio
    case_studies: List[CaseStudy] = Field(default_factory=list)
    clients: List[str] = Field(default_factory=list)  # Notable clients
    
    # Visibility
    visibility_score: Optional[VisibilityScore] = None
    
    # Social media
    social_media: Dict[str, str] = Field(default_factory=dict)
    
    # Metadata
    sources: List[DataSource] = Field(default_factory=list)
    first_seen: datetime = Field(default_factory=datetime.utcnow)
    last_updated: datetime = Field(default_factory=datetime.utcnow)
    data_quality_score: int = Field(50, ge=0, le=100)
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "agency_12345",
                "name": "Digital Dynamos",
                "tagline": "Data-Driven Marketing Excellence",
                "description": "Full-service digital marketing agency...",
                "website": "https://digitaldynamos.com",
                "founded_year": 2015,
                "headquarters": "San Francisco, CA, USA",
                "locations": ["San Francisco", "New York", "London"],
                "team_size": "51-200",
                "specializations": ["SEO", "PPC", "Content Marketing"],
                "industries_served": ["SaaS", "E-commerce"],
                "budget_range": {
                    "min": 50000,
                    "max": 500000,
                    "currency": "USD",
                    "per": "project"
                },
                "overall_rating": 4.8,
                "certifications": ["Google Partner", "HubSpot Platinum"],
                "clients": ["Airbnb", "Shopify", "Zoom"]
            }
        }


class AgencySearchQuery(BaseModel):
    """Search query parameters"""
    q: Optional[str] = None
    specialization: Optional[AgencySpecialization] = None
    industry: Optional[Industry] = None
    location: Optional[str] = None
    min_budget: Optional[float] = Field(None, ge=0)
    max_budget: Optional[float] = Field(None, ge=0)
    min_team_size: Optional[int] = Field(None, ge=1)
    min_rating: Optional[float] = Field(None, ge=0, le=5)
    has_case_studies: Optional[bool] = None
    min_visibility_score: Optional[int] = Field(None, ge=0, le=100)
    limit: int = Field(10, ge=1, le=100)
    offset: int = Field(0, ge=0)


class AgencySearchResponse(BaseModel):
    """Search response"""
    total: int
    limit: int
    offset: int
    results: List[Agency]


class HealthCheck(BaseModel):
    """API health check"""
    status: str = "healthy"
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    version: str = "1.0.0"
    total_agencies: int = 0
