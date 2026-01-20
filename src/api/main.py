"""
Marketing Agency Directory API
AI Visibility scores for agencies - find the perfect marketing partner
"""

import os
from datetime import datetime
from typing import List, Optional
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

from src.models.agency import (
    Agency,
    AgencySearchQuery,
    AgencySearchResponse,
    AgencySpecialization,
    Industry,
    HealthCheck
)
from src.utils.data_manager import DataManager
from src.utils.visibility_scorer import calculate_visibility_score

load_dotenv()

data_manager = DataManager()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown"""
    print("📊 Marketing Agency Directory API starting...")
    await data_manager.initialize()
    print(f"✅ Loaded {await data_manager.count()} agencies")
    yield
    print("👋 Shutting down...")
    await data_manager.close()


app = FastAPI(
    title="Marketing Agency Directory API",
    description="Find the perfect marketing agency with AI visibility scores and comprehensive data",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Root & Health
@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Marketing Agency Directory API",
        "version": "1.0.0",
        "documentation": "/docs",
        "github": "https://github.com/francesca-tabor-ai/Marketing-Agency-Directory-API"
    }


@app.get("/health", response_model=HealthCheck, tags=["Health"])
async def health():
    total = await data_manager.count()
    return HealthCheck(
        status="healthy",
        timestamp=datetime.utcnow(),
        total_agencies=total
    )


# Agency Endpoints
@app.get("/api/v1/agencies/search", response_model=AgencySearchResponse, tags=["Agencies"])
async def search_agencies(
    q: Optional[str] = Query(None, description="Search term"),
    specialization: Optional[AgencySpecialization] = None,
    industry: Optional[Industry] = None,
    location: Optional[str] = None,
    min_budget: Optional[float] = Query(None, ge=0),
    max_budget: Optional[float] = Query(None, ge=0),
    min_team_size: Optional[int] = Query(None, ge=1),
    min_rating: Optional[float] = Query(None, ge=0, le=5),
    has_case_studies: Optional[bool] = None,
    min_visibility_score: Optional[int] = Query(None, ge=0, le=100),
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    """
    Search for marketing agencies with filters
    
    **Example:**
    `/api/v1/agencies/search?specialization=SEO&location=New York&min_budget=50000`
    """
    filters = {
        "q": q,
        "specialization": specialization,
        "industry": industry,
        "location": location,
        "min_budget": min_budget,
        "max_budget": max_budget,
        "min_team_size": min_team_size,
        "min_rating": min_rating,
        "has_case_studies": has_case_studies,
        "min_visibility_score": min_visibility_score
    }
    
    filters = {k: v for k, v in filters.items() if v is not None}
    
    results = await data_manager.search(filters, limit=limit, offset=offset)
    total = await data_manager.count_filtered(filters)
    
    return AgencySearchResponse(
        total=total,
        limit=limit,
        offset=offset,
        results=results
    )


@app.get("/api/v1/agencies/{agency_id}", response_model=Agency, tags=["Agencies"])
async def get_agency(agency_id: str):
    """Get detailed agency information"""
    agency = await data_manager.get_by_id(agency_id)
    
    if not agency:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Agency '{agency_id}' not found"
        )
    
    return agency


@app.get("/api/v1/agencies/specialization/{specialization}", response_model=List[Agency], tags=["Agencies"])
async def get_agencies_by_specialization(
    specialization: AgencySpecialization,
    limit: int = Query(20, ge=1, le=100)
):
    """Get agencies by specialization (SEO, PPC, etc.)"""
    results = await data_manager.filter_by_specialization(specialization, limit=limit)
    return results


@app.get("/api/v1/agencies/industry/{industry}", response_model=List[Agency], tags=["Agencies"])
async def get_agencies_by_industry(
    industry: Industry,
    limit: int = Query(20, ge=1, le=100)
):
    """Get agencies that serve a specific industry"""
    results = await data_manager.filter_by_industry(industry, limit=limit)
    return results


@app.get("/api/v1/agencies/top-rated", response_model=List[Agency], tags=["Agencies"])
async def get_top_rated_agencies(
    specialization: Optional[AgencySpecialization] = None,
    limit: int = Query(10, ge=1, le=50)
):
    """Get top-rated agencies, optionally filtered by specialization"""
    results = await data_manager.get_top_rated(specialization=specialization, limit=limit)
    return results


# Case Studies
@app.get("/api/v1/agencies/{agency_id}/case-studies", tags=["Case Studies"])
async def get_agency_case_studies(agency_id: str):
    """Get case studies for an agency"""
    agency = await data_manager.get_by_id(agency_id)
    
    if not agency:
        raise HTTPException(status_code=404, detail="Agency not found")
    
    return {
        "agency_id": agency_id,
        "agency_name": agency.name,
        "case_studies": agency.case_studies
    }


# Comparison
@app.post("/api/v1/agencies/compare", tags=["Advanced"])
async def compare_agencies(agency_ids: List[str]):
    """Compare multiple agencies side-by-side"""
    if len(agency_ids) < 2:
        raise HTTPException(status_code=400, detail="Need at least 2 agencies")
    
    if len(agency_ids) > 10:
        raise HTTPException(status_code=400, detail="Maximum 10 agencies")
    
    agencies = []
    for aid in agency_ids:
        agency = await data_manager.get_by_id(aid)
        if agency:
            agencies.append(agency)
    
    if not agencies:
        raise HTTPException(status_code=404, detail="No agencies found")
    
    return {
        "total_compared": len(agencies),
        "agencies": agencies
    }


# Visibility Score
@app.get("/api/v1/agencies/{agency_id}/visibility-score", tags=["Advanced"])
async def get_visibility_score(agency_id: str):
    """Get AI visibility score for an agency"""
    agency = await data_manager.get_by_id(agency_id)
    
    if not agency:
        raise HTTPException(status_code=404, detail="Agency not found")
    
    if not agency.visibility_score:
        score = await calculate_visibility_score(agency)
        agency.visibility_score = score
        await data_manager.update(agency)
    
    return agency.visibility_score


# Statistics
@app.get("/api/v1/stats/overview", tags=["Statistics"])
async def get_stats():
    """Get API statistics"""
    total = await data_manager.count()
    by_specialization = await data_manager.get_specialization_distribution()
    by_location = await data_manager.get_location_distribution()
    
    return {
        "total_agencies": total,
        "by_specialization": by_specialization,
        "top_locations": by_location[:10],
        "last_updated": datetime.utcnow()
    }


# Error handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code,
            "timestamp": datetime.utcnow().isoformat()
        }
    )


if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", 8000))
    
    print(f"🚀 Starting Marketing Agency API on http://{host}:{port}")
    print(f"📚 Documentation: http://{host}:{port}/docs")
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )
