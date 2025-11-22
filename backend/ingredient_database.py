"""
Comprehensive ingredient knowledge base for skincare analysis
"""

INGREDIENT_DATABASE = {
    # === BENEFICIAL ACTIVES ===
    "salicylic acid": {
        "category": "active",
        "benefits": ["acne-fighting", "exfoliation", "unclog pores", "oil control"],
        "concerns": ["sensitive skin", "over-exfoliation"],
        "comedogenic_rating": 0,
        "description": "Beta-hydroxy acid (BHA) that penetrates pores to fight acne and blackheads"
    },
    "niacinamide": {
        "category": "active",
        "benefits": ["oil control", "pore minimizing", "brightening", "barrier support", "anti-inflammatory"],
        "concerns": [],
        "comedogenic_rating": 0,
        "description": "Vitamin B3 that helps with multiple skin concerns including acne and aging"
    },
    "hyaluronic acid": {
        "category": "hydrator",
        "benefits": ["hydration", "plumping", "moisture retention"],
        "concerns": [],
        "comedogenic_rating": 0,
        "description": "Powerful humectant that can hold 1000x its weight in water"
    },
    "retinol": {
        "category": "active",
        "benefits": ["anti-aging", "cell turnover", "acne treatment", "texture improvement"],
        "concerns": ["sensitivity", "sun sensitivity", "pregnancy", "irritation"],
        "comedogenic_rating": 0,
        "description": "Vitamin A derivative - gold standard for anti-aging and acne"
    },
    "vitamin c": {
        "category": "active",
        "benefits": ["brightening", "antioxidant", "anti-aging", "collagen production"],
        "concerns": ["sensitivity", "oxidation"],
        "comedogenic_rating": 0,
        "description": "Powerful antioxidant that brightens and protects skin"
    },
    "glycolic acid": {
        "category": "active",
        "benefits": ["exfoliation", "brightening", "texture improvement", "anti-aging"],
        "concerns": ["sensitive skin", "over-exfoliation", "sun sensitivity"],
        "comedogenic_rating": 0,
        "description": "Alpha-hydroxy acid (AHA) for surface exfoliation"
    },
    "lactic acid": {
        "category": "active",
        "benefits": ["gentle exfoliation", "hydration", "brightening"],
        "concerns": ["sensitive skin", "sun sensitivity"],
        "comedogenic_rating": 0,
        "description": "Gentle AHA that exfoliates while hydrating"
    },
    "ceramides": {
        "category": "barrier support",
        "benefits": ["barrier repair", "hydration", "protection", "moisture retention"],
        "concerns": [],
        "comedogenic_rating": 0,
        "description": "Essential lipids that strengthen the skin barrier"
    },
    "peptides": {
        "category": "active",
        "benefits": ["anti-aging", "firming", "collagen support", "wrinkle reduction"],
        "concerns": [],
        "comedogenic_rating": 0,
        "description": "Amino acid chains that support skin structure and firmness"
    },
    "azelaic acid": {
        "category": "active",
        "benefits": ["acne-fighting", "brightening", "anti-inflammatory", "rosacea"],
        "concerns": [],
        "comedogenic_rating": 0,
        "description": "Multi-tasking acid for acne, pigmentation, and rosacea"
    },
    
    # === POTENTIALLY PROBLEMATIC ===
    "coconut oil": {
        "category": "emollient",
        "benefits": ["moisturizing"],
        "concerns": ["acne-prone", "oily skin", "clogged pores"],
        "comedogenic_rating": 4,
        "description": "Highly comedogenic oil that can severely clog pores"
    },
    "isopropyl myristate": {
        "category": "emollient",
        "benefits": ["texture enhancement"],
        "concerns": ["acne-prone", "clogged pores"],
        "comedogenic_rating": 5,
        "description": "Very comedogenic - avoid if acne-prone"
    },
    "fragrance": {
        "category": "additive",
        "benefits": [],
        "concerns": ["sensitive skin", "irritation", "allergies", "eczema"],
        "comedogenic_rating": 0,
        "description": "Common irritant, especially for sensitive skin"
    },
    "parfum": {
        "category": "additive",
        "benefits": [],
        "concerns": ["sensitive skin", "irritation", "allergies"],
        "comedogenic_rating": 0,
        "description": "Fragrance - potential irritant"
    },
    "alcohol denat": {
        "category": "solvent",
        "benefits": ["quick absorption", "texture"],
        "concerns": ["dry skin", "sensitive skin", "barrier damage", "irritation"],
        "comedogenic_rating": 0,
        "description": "Drying alcohol that can irritate and damage skin barrier"
    },
    "sodium lauryl sulfate": {
        "category": "surfactant",
        "benefits": ["cleansing"],
        "concerns": ["sensitive skin", "dryness", "irritation"],
        "comedogenic_rating": 0,
        "description": "Harsh cleanser that can strip skin"
    },
    
    # === NEUTRAL/SUPPORTIVE ===
    "glycerin": {
        "category": "hydrator",
        "benefits": ["hydration", "moisture retention"],
        "concerns": [],
        "comedogenic_rating": 0,
        "description": "Excellent humectant that hydrates without clogging pores"
    },
    "squalane": {
        "category": "emollient",
        "benefits": ["moisturizing", "non-comedogenic", "lightweight"],
        "concerns": [],
        "comedogenic_rating": 0,
        "description": "Lightweight oil suitable for all skin types"
    },
    "centella asiatica": {
        "category": "soothing",
        "benefits": ["calming", "healing", "anti-inflammatory", "barrier repair"],
        "concerns": [],
        "comedogenic_rating": 0,
        "description": "Soothing botanical extract (also called Cica)"
    },
    "green tea extract": {
        "category": "antioxidant",
        "benefits": ["antioxidant", "anti-inflammatory", "calming"],
        "concerns": [],
        "comedogenic_rating": 0,
        "description": "Powerful antioxidant that calms and protects"
    },
    "benzoyl peroxide": {
        "category": "active",
        "benefits": ["acne-fighting", "antibacterial"],
        "concerns": ["dryness", "bleaching fabrics", "retinol interaction"],
        "comedogenic_rating": 0,
        "description": "Powerful acne treatment that kills bacteria"
    },
    "zinc oxide": {
        "category": "sunscreen",
        "benefits": ["sun protection", "calming", "mineral"],
        "concerns": ["white cast"],
        "comedogenic_rating": 0,
        "description": "Physical sunscreen ingredient - excellent for sensitive skin"
    },
    "titanium dioxide": {
        "category": "sunscreen",
        "benefits": ["sun protection", "mineral"],
        "concerns": ["white cast"],
        "comedogenic_rating": 0,
        "description": "Physical sunscreen ingredient"
    },
    "water": {
        "category": "solvent",
        "benefits": ["base ingredient"],
        "concerns": [],
        "comedogenic_rating": 0,
        "description": "Universal solvent - base of most products"
    },
    "aloe vera": {
        "category": "soothing",
        "benefits": ["soothing", "hydrating", "healing"],
        "concerns": [],
        "comedogenic_rating": 0,
        "description": "Calming and hydrating plant extract"
    },
    "shea butter": {
        "category": "emollient",
        "benefits": ["moisturizing", "nourishing"],
        "concerns": ["heavy texture"],
        "comedogenic_rating": 0,
        "description": "Rich moisturizer - great for dry skin"
    },
    "jojoba oil": {
        "category": "emollient",
        "benefits": ["moisturizing", "similar to skin's sebum"],
        "concerns": [],
        "comedogenic_rating": 2,
        "description": "Balancing oil that mimics skin's natural oils"
    },
    "tea tree oil": {
        "category": "active",
        "benefits": ["antibacterial", "acne-fighting"],
        "concerns": ["irritation", "sensitivity"],
        "comedogenic_rating": 0,
        "description": "Natural antibacterial - use diluted"
    },
}

def normalize_ingredient_name(name: str) -> str:
    """Normalize ingredient name for matching"""
    return name.lower().strip()

def get_ingredient_info(ingredient_name: str) -> dict:
    """Get information about an ingredient"""
    normalized = normalize_ingredient_name(ingredient_name)
    
    # Direct match
    if normalized in INGREDIENT_DATABASE:
        return INGREDIENT_DATABASE[normalized]
    
    # Partial match
    for key, value in INGREDIENT_DATABASE.items():
        if key in normalized or normalized in key:
            return value
    
    # Unknown ingredient
    return {
        "category": "unknown",
        "benefits": [],
        "concerns": [],
        "comedogenic_rating": None,
        "description": "Ingredient not in database - may be safe but unknown"
    }

def assess_ingredient_safety(ingredient_name: str, user_profile: dict) -> dict:
    """
    Assess if an ingredient is safe for a specific user
    Returns: {"status": "helpful/neutral/harmful", "reasons": [...]}
    """
    info = get_ingredient_info(ingredient_name)
    user_concerns = [c.lower() for c in user_profile.get("skin_concerns", [])]
    user_type = user_profile.get("skin_type", "").lower()
    user_allergies = [a.lower() for a in user_profile.get("allergies", [])]
    
    status = "neutral"
    reasons = []
    
    # Check allergies first
    if ingredient_name.lower() in user_allergies:
        return {
            "status": "harmful",
            "reasons": ["You marked this as an allergy/sensitivity"],
            "info": info
        }
    
    # Check for common allergens
    if info["category"] == "additive" and "fragrance" in ingredient_name.lower():
        if "sensitive" in user_type or "sensitive skin" in user_concerns:
            status = "harmful"
            reasons.append("Fragrance can irritate sensitive skin")
    
    # Check comedogenic rating for acne-prone skin
    if any(term in " ".join(user_concerns) for term in ["acne", "breakout", "pores", "oily"]):
        if info.get("comedogenic_rating", 0) >= 3:
            status = "harmful"
            reasons.append(f"Highly comedogenic (rating {info['comedogenic_rating']}/5) - likely to clog pores and cause breakouts")
    
    # Check if ingredient addresses user concerns
    if info.get("benefits"):
        for benefit in info["benefits"]:
            for concern in user_concerns:
                if concern in benefit or benefit in concern:
                    if status != "harmful":
                        status = "helpful"
                    reasons.append(f"Helps with {concern} - {info['description']}")
                    break
    
    # Check concerns
    if info.get("concerns"):
        for concern in info["concerns"]:
            if concern in user_type or concern in user_concerns:
                if status != "helpful":
                    status = "harmful"
                reasons.append(f"May cause issues for {concern}")
    
    # Remove duplicates
    reasons = list(dict.fromkeys(reasons))
    
    # Add general info if neutral
    if not reasons and info.get("description"):
        reasons.append(info["description"])
    
    return {
        "status": status,
        "reasons": reasons,
        "info": info
    }

