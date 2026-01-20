"""
Data Manager for Marketing Agency Directory API
"""

import json
import os
from datetime import datetime
from typing import List, Optional, Dict, Any
from pathlib import Path

from src.models.agency import Agency, AgencySpecialization, Industry


class DataManager:
    """Manages agency data using JSON storage"""
    
    def __init__(self, data_file: str = None):
        if data_file is None:
            data_file = os.getenv("JSON_DATA_PATH", "src/data/agencies.json")
        
        self.data_file = Path(data_file)
        self.agencies: Dict[str, Agency] = {}
        self._ensure_data_dir()
    
    def _ensure_data_dir(self):
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        if not self.data_file.exists():
            with open(self.data_file, 'w') as f:
                json.dump([], f)
    
    async def initialize(self):
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            self.agencies = {}
            for item in data:
                try:
                    agency = Agency(**item)
                    self.agencies[agency.id] = agency
                except Exception as e:
                    print(f"Warning: Failed to load agency: {e}")
            
            print(f"✅ Loaded {len(self.agencies)} agencies")
        except:
            self.agencies = {}
    
    async def save(self):
        data = [agency.model_dump(mode='json') for agency in self.agencies.values()]
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2, default=str)
    
    async def close(self):
        await self.save()
    
    async def add(self, agency: Agency) -> Agency:
        self.agencies[agency.id] = agency
        await self.save()
        return agency
    
    async def update(self, agency: Agency) -> Agency:
        agency.last_updated = datetime.utcnow()
        self.agencies[agency.id] = agency
        await self.save()
        return agency
    
    async def get_by_id(self, agency_id: str) -> Optional[Agency]:
        return self.agencies.get(agency_id)
    
    async def count(self) -> int:
        return len(self.agencies)
    
    async def search(self, filters: Dict[str, Any], limit: int = 10, offset: int = 0) -> List[Agency]:
        results = list(self.agencies.values())
        
        if "q" in filters and filters["q"]:
            query = filters["q"].lower()
            results = [
                a for a in results
                if query in a.name.lower()
                or (a.description and query in a.description.lower())
                or (a.tagline and query in a.tagline.lower())
            ]
        
        if "specialization" in filters:
            spec = filters["specialization"]
            results = [a for a in results if spec in a.specializations]
        
        if "industry" in filters:
            ind = filters["industry"]
            results = [a for a in results if ind in a.industries_served]
        
        if "location" in filters:
            loc = filters["location"].lower()
            results = [
                a for a in results
                if (a.headquarters and loc in a.headquarters.lower())
                or any(loc in l.lower() for l in a.locations)
            ]
        
        if "min_budget" in filters and filters["min_budget"] is not None:
            min_b = filters["min_budget"]
            results = [a for a in results if a.budget_range and a.budget_range.min >= min_b]
        
        if "min_rating" in filters and filters["min_rating"] is not None:
            min_r = filters["min_rating"]
            results = [a for a in results if a.overall_rating and a.overall_rating >= min_r]
        
        if "has_case_studies" in filters and filters["has_case_studies"]:
            results = [a for a in results if len(a.case_studies) > 0]
        
        if "min_visibility_score" in filters and filters["min_visibility_score"] is not None:
            min_v = filters["min_visibility_score"]
            results = [
                a for a in results
                if a.visibility_score and a.visibility_score.overall >= min_v
            ]
        
        results.sort(
            key=lambda a: (
                -(a.visibility_score.overall if a.visibility_score else 0),
                -(a.overall_rating if a.overall_rating else 0)
            )
        )
        
        return results[offset:offset + limit]
    
    async def count_filtered(self, filters: Dict[str, Any]) -> int:
        results = await self.search(filters, limit=999999, offset=0)
        return len(results)
    
    async def filter_by_specialization(self, spec: AgencySpecialization, limit: int = 20) -> List[Agency]:
        results = [a for a in self.agencies.values() if spec in a.specializations]
        results.sort(key=lambda a: -(a.overall_rating if a.overall_rating else 0))
        return results[:limit]
    
    async def filter_by_industry(self, industry: Industry, limit: int = 20) -> List[Agency]:
        results = [a for a in self.agencies.values() if industry in a.industries_served]
        results.sort(key=lambda a: -(a.overall_rating if a.overall_rating else 0))
        return results[:limit]
    
    async def get_top_rated(self, specialization: Optional[AgencySpecialization] = None, limit: int = 10) -> List[Agency]:
        results = list(self.agencies.values())
        
        if specialization:
            results = [a for a in results if specialization in a.specializations]
        
        results = [a for a in results if a.overall_rating is not None]
        results.sort(key=lambda a: -a.overall_rating)
        return results[:limit]
    
    async def get_specialization_distribution(self) -> Dict[str, int]:
        dist = {}
        for agency in self.agencies.values():
            for spec in agency.specializations:
                key = spec.value if hasattr(spec, 'value') else str(spec)
                dist[key] = dist.get(key, 0) + 1
        return dict(sorted(dist.items(), key=lambda x: x[1], reverse=True))
    
    async def get_location_distribution(self) -> List[Dict[str, Any]]:
        dist = {}
        for agency in self.agencies.values():
            if agency.headquarters:
                dist[agency.headquarters] = dist.get(agency.headquarters, 0) + 1
        
        return [{"location": k, "count": v} for k, v in sorted(dist.items(), key=lambda x: x[1], reverse=True)]
