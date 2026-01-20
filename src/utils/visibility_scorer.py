"""
AI Visibility Scorer
Calculates how discoverable a company is across AI platforms (GEO score)
This is your UNIQUE DIFFERENTIATOR - no one else has this!
"""

from datetime import datetime
from typing import Optional
import re

from src.models.company import Company, VisibilityScore


async def calculate_visibility_score(company: Company) -> VisibilityScore:
    """
    Calculate AI Visibility Score for a company
    
    This is a simplified version. Full implementation would:
    1. Query each AI platform (ChatGPT, Claude, Perplexity, etc.)
    2. Check if company appears in results
    3. Analyze citation quality and frequency
    4. Check structured data presence
    
    For MVP, we use heuristics based on available data:
    - Website quality
    - Social media presence
    - Funding (as proxy for prominence)
    - Description quality
    - Number of products
    """
    
    scores = {
        'overall': 0,
        'chatgpt': None,
        'claude': None,
        'perplexity': None,
        'gemini': None,
        'copilot': None
    }
    
    # Base score components
    website_score = _score_website(company)
    social_score = _score_social_media(company)
    funding_score = _score_funding(company)
    description_score = _score_description(company)
    products_score = _score_products(company)
    sources_score = _score_sources(company)
    
    # Calculate overall score (weighted average)
    overall = (
        website_score * 0.25 +
        social_score * 0.15 +
        funding_score * 0.15 +
        description_score * 0.20 +
        products_score * 0.15 +
        sources_score * 0.10
    )
    
    scores['overall'] = int(min(100, max(0, overall)))
    
    # Platform-specific scores (simplified - would query each platform in production)
    # For now, add some variance to make it interesting
    base = scores['overall']
    scores['chatgpt'] = min(100, base + _platform_bonus(company, 'chatgpt'))
    scores['claude'] = min(100, base + _platform_bonus(company, 'claude'))
    scores['perplexity'] = min(100, base + _platform_bonus(company, 'perplexity'))
    scores['gemini'] = min(100, base + _platform_bonus(company, 'gemini'))
    scores['copilot'] = min(100, base + _platform_bonus(company, 'copilot'))
    
    return VisibilityScore(
        overall=scores['overall'],
        chatgpt=scores['chatgpt'],
        claude=scores['claude'],
        perplexity=scores['perplexity'],
        gemini=scores['gemini'],
        copilot=scores['copilot'],
        last_calculated=datetime.utcnow()
    )


def _score_website(company: Company) -> float:
    """
    Score website presence (0-100)
    
    Factors:
    - Has website: +40
    - HTTPS: +10
    - Domain authority indicators: +20
    - Clean URL structure: +10
    - Known domain (.com, .ai, etc.): +20
    """
    if not company.website:
        return 0
    
    score = 40  # Base for having a website
    
    website_str = str(company.website)
    
    # HTTPS
    if website_str.startswith('https://'):
        score += 10
    
    # Quality domain extensions
    if any(ext in website_str for ext in ['.com', '.ai', '.io', '.org']):
        score += 20
    
    # Clean URL (no excessive parameters)
    if '?' not in website_str and len(website_str) < 50:
        score += 10
    
    # Professional subdomain structure
    if website_str.count('.') <= 2:
        score += 20
    
    return min(100, score)


def _score_social_media(company: Company) -> float:
    """
    Score social media presence (0-100)
    
    Each platform adds points:
    - Twitter: 30
    - LinkedIn: 25
    - GitHub: 25
    - YouTube: 10
    - Others: 5 each
    """
    if not company.social_media:
        return 0
    
    score = 0
    social = company.social_media
    
    if social.twitter:
        score += 30
    if social.linkedin:
        score += 25
    if social.github:
        score += 25
    if social.youtube:
        score += 10
    if social.facebook:
        score += 5
    if social.instagram:
        score += 5
    
    return min(100, score)


def _score_funding(company: Company) -> float:
    """
    Score based on funding (0-100)
    
    Funding correlates with prominence and AI platform visibility
    """
    if not company.funding or not company.funding.total_raised_usd:
        return 20  # Base score for unfunded startups
    
    funding = company.funding.total_raised_usd
    
    # Logarithmic scale
    if funding >= 1_000_000_000:  # $1B+
        return 100
    elif funding >= 100_000_000:  # $100M+
        return 90
    elif funding >= 10_000_000:  # $10M+
        return 75
    elif funding >= 1_000_000:  # $1M+
        return 60
    elif funding >= 100_000:  # $100K+
        return 45
    else:
        return 30


def _score_description(company: Company) -> float:
    """
    Score description quality (0-100)
    
    Factors:
    - Has description: +30
    - Length (optimal 100-500 chars): +30
    - Keywords/semantic richness: +20
    - Proper grammar/formatting: +20
    """
    if not company.description:
        return 0
    
    desc = company.description
    score = 30  # Base for having description
    
    # Length (sweet spot is 100-500 characters)
    length = len(desc)
    if 100 <= length <= 500:
        score += 30
    elif 50 <= length < 100:
        score += 20
    elif length > 500:
        score += 15
    
    # Keyword richness (simple check for AI-related terms)
    ai_keywords = ['ai', 'artificial intelligence', 'machine learning', 'neural', 'deep learning', 'llm']
    if any(keyword in desc.lower() for keyword in ai_keywords):
        score += 20
    
    # Proper capitalization (starts with capital letter)
    if desc[0].isupper():
        score += 10
    
    # Has punctuation (indicates complete sentences)
    if any(p in desc for p in ['.', '!', '?']):
        score += 10
    
    return min(100, score)


def _score_products(company: Company) -> float:
    """
    Score based on products (0-100)
    
    Multiple products = more prominent company
    """
    if not company.products:
        return 30  # Base score
    
    num_products = len(company.products)
    
    # Score based on number of products
    score = 30 + (num_products * 15)
    
    # Bonus for products with descriptions
    products_with_desc = sum(1 for p in company.products if p.description)
    score += products_with_desc * 5
    
    # Bonus for products with URLs
    products_with_url = sum(1 for p in company.products if p.url)
    score += products_with_url * 5
    
    return min(100, score)


def _score_sources(company: Company) -> float:
    """
    Score based on data sources (0-100)
    
    More sources = more prominent company
    """
    if not company.sources:
        return 20
    
    num_sources = len(company.sources)
    
    # Base score increases with sources
    score = 20 + (num_sources * 15)
    
    # Bonus for high-authority sources
    high_authority = ['crunchbase', 'techcrunch', 'forbes', 'producthunt']
    for source in company.sources:
        if any(auth in source.name.lower() for auth in high_authority):
            score += 10
    
    return min(100, score)


def _platform_bonus(company: Company, platform: str) -> int:
    """
    Calculate platform-specific bonus/penalty (-5 to +5)
    
    In production, this would:
    1. Query the specific AI platform
    2. Check if company appears
    3. Analyze citation quality
    
    For MVP, we use heuristics based on company traits
    """
    bonus = 0
    
    # ChatGPT favors well-funded companies
    if platform == 'chatgpt' and company.funding:
        if company.funding.total_raised_usd and company.funding.total_raised_usd > 10_000_000:
            bonus += 3
    
    # Claude favors companies with good documentation
    if platform == 'claude' and company.description:
        if len(company.description) > 200:
            bonus += 3
    
    # Perplexity favors companies with multiple sources
    if platform == 'perplexity' and len(company.sources) >= 3:
        bonus += 3
    
    # Gemini favors companies with social media
    if platform == 'gemini' and company.social_media:
        if company.social_media.linkedin or company.social_media.twitter:
            bonus += 3
    
    # Copilot favors code-related companies
    if platform == 'copilot':
        if any('code' in str(cat).lower() for cat in company.categories):
            bonus += 5
        if company.social_media and company.social_media.github:
            bonus += 3
    
    return bonus


# ==========================================
# Batch scoring
# ==========================================

async def score_companies(companies: list[Company]) -> list[Company]:
    """Score multiple companies"""
    for company in companies:
        if not company.visibility_score:
            company.visibility_score = await calculate_visibility_score(company)
    
    return companies


# ==========================================
# CLI for testing
# ==========================================

if __name__ == "__main__":
    import asyncio
    from src.models.company import SocialMedia, Funding, FundingRound
    
    # Test with sample company
    test_company = Company(
        id="comp_test",
        name="Test AI Company",
        description="An innovative AI company building the future of machine learning and natural language processing.",
        website="https://testai.com",
        founded_year=2022,
        categories=[Company Category.LLM, CompanyCategory.NLP],
        social_media=SocialMedia(
            twitter="@testai",
            linkedin="company/testai",
            github="testai"
        ),
        funding=Funding(
            total_raised="5M USD",
            total_raised_usd=5000000,
            last_round=FundingRound.SEED
        ),
        sources=[
            DataSource(name="ProductHunt", url="https://producthunt.com/testai"),
            DataSource(name="Crunchbase", url="https://crunchbase.com/testai")
        ]
    )
    
    async def test():
        score = await calculate_visibility_score(test_company)
        
        print("🎯 AI Visibility Score Test")
        print("=" * 50)
        print(f"Overall Score: {score.overall}/100")
        print(f"\nPlatform Scores:")
        print(f"  ChatGPT:    {score.chatgpt}/100")
        print(f"  Claude:     {score.claude}/100")
        print(f"  Perplexity: {score.perplexity}/100")
        print(f"  Gemini:     {score.gemini}/100")
        print(f"  Copilot:    {score.copilot}/100")
    
    asyncio.run(test())
