from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import spacy
import re
import json
from difflib import get_close_matches
from keywords_config import *

app = FastAPI()

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Load dishes from JSON file
def load_dishes_from_json():
    """Load the 500 dishes from the exported JSON file"""
    try:
        with open('menupro_menus_fedy.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            return [item['dishName'] for item in data]
    except FileNotFoundError:
        print("Warning: menupro_menus_fedy.json not found, using fallback dishes")
        return ["pizza", "burger", "sandwich", "salade"]  # Fallback

# Load dishes at startup
REAL_DISHES = load_dishes_from_json()

# -----------------------------
# ENHANCED DISH MATCHING SYSTEM
# -----------------------------

def normalize_text_for_matching(text: str) -> str:
    """Normalize text for better matching"""
    # Convert to lowercase
    text = text.lower().strip()
    
    # Replace numbers with letters (Tunisian dialect)
    for num, letter in NUMBER_TO_LETTER_MAP.items():
        text = text.replace(num, letter)
    
    # Remove extra spaces and punctuation
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def find_dish_variants(word: str) -> str:
    """Check if word is a known variant and return canonical form"""
    normalized = normalize_text_for_matching(word)
    
    # Direct variant lookup
    if normalized in DISH_VARIANTS:
        return DISH_VARIANTS[normalized]
    
    # Check original word too
    if word.lower() in DISH_VARIANTS:
        return DISH_VARIANTS[word.lower()]
    
    return word

def enhanced_fuzzy_match(query: str, dish_list: list, threshold=0.7):
    """Enhanced fuzzy matching with normalization"""
    normalized_query = normalize_text_for_matching(query)
    
    # Create normalized dish list for comparison
    normalized_dishes = [(normalize_text_for_matching(dish), dish) for dish in dish_list]
    
    # Try fuzzy matching on normalized text
    normalized_dish_names = [norm_dish for norm_dish, _ in normalized_dishes]
    matches = get_close_matches(normalized_query, normalized_dish_names, n=1, cutoff=threshold)
    
    if matches:
        # Find original dish name
        for norm_dish, original_dish in normalized_dishes:
            if norm_dish == matches[0]:
                return original_dish
    
    return None
# -----------------------------
# MODELS
# -----------------------------
class QueryRequest(BaseModel):
    text: str

class QueryResponse(BaseModel):
    searchMode: str
    restoOrCategory: str | None
    dishName: str | None
    cuisine: str | None
    placeName: str | None
    lat: float | None
    lng: float | None
    radius: int | None
    minPrice: int | None
    maxPrice: int | None
    minRating: int | None
    maxRating: int | None
    sortBy: str | None

# -----------------------------
# HELPERS
# -----------------------------
def normalize_text(text: str) -> str:
    return text.lower().strip()

def extract_city(text: str):
    """Extract city from text, checking location map first"""
    text_lower = text.lower()
    
    # Check location nicknames first
    for nickname, city in LOCATION_MAP.items():
        if nickname in text_lower:
            return city
    
    # Then check actual city names (case-insensitive) with word boundaries
    for city in TUNISIA_CITIES:
        city_lower = city.lower()
        
        # Use word boundaries to avoid partial matches like "tunisien" matching "tunis"
        import re
        pattern = r'\b' + re.escape(city_lower) + r'\b'
        if re.search(pattern, text_lower):
            # Return proper capitalized form
            if "tunis" in city_lower or "tounes" in city_lower:
                return "Tunis"
            elif "sousse" in city_lower or "soussi" in city_lower or "soussa" in city_lower:
                return "Sousse"
            elif "sfax" in city_lower:
                return "Sfax"
            elif "bizerte" in city_lower:
                return "Bizerte"
            elif "nabeul" in city_lower:
                return "Nabeul"
            elif "ariana" in city_lower:
                return "Ariana"
            elif "ben arous" in city_lower:
                return "Ben Arous"
            elif "manouba" in city_lower:
                return "Manouba"
            elif "monastir" in city_lower:
                return "Monastir"
    
    return None

def extract_all_numbers_with_context(text: str):
    """
    Extract all numbers with their surrounding context (10 chars before/after)
    Returns list of tuples: (number, context_string, position)
    """
    results = []
    for match in re.finditer(r"\d+", text):
        number = int(match.group())
        pos = match.start()
        
        # Get context (10 chars before and after)
        context_start = max(0, pos - 10)
        context_end = min(len(text), pos + len(match.group()) + 10)
        context = text[context_start:context_end]
        
        results.append((number, context, pos))
    
    return results

def extract_price_range(text: str):
    """Extract price range if pattern exists"""
    for pattern in RANGE_PATTERNS:
        match = re.search(pattern, text)
        if match:
            # Check if this is a price range (contains currency nearby)
            context_start = max(0, match.start() - 20)
            context_end = min(len(text), match.end() + 20)
            context = text[context_start:context_end]
            
            if contains_any(context, CURRENCY_KEYWORDS):
                return int(match.group(1)), int(match.group(2))
    
    return None, None

def contains_any(text: str, keywords: list):
    return any(k in text for k in keywords)

def is_rating_context(context: str) -> bool:
    """Check if context indicates this number is a rating"""
    return contains_any(context, RATING_KEYWORDS)

def is_price_context(context: str) -> bool:
    """Check if context indicates this number is a price"""
    return contains_any(context, CURRENCY_KEYWORDS)

def get_price_direction(context: str, full_text: str) -> str:
    """
    Determine if price should be min or max
    Returns: 'min', 'max', or 'max_fallback'
    """
    if contains_any(context, MIN_PRICE_KEYWORDS) or contains_any(full_text, MIN_PRICE_KEYWORDS):
        return 'min'
    elif contains_any(context, MAX_PRICE_KEYWORDS) or contains_any(full_text, MAX_PRICE_KEYWORDS):
        return 'max'
    else:
        return 'max_fallback'  # Default to maxPrice

def extract_cuisine(text: str):
    """Extract cuisine category if present"""
    for keyword, cuisine in CUISINE_MAP.items():
        if keyword in text:
            return cuisine
    return None

def fuzzy_match_dish(word: str, dish_list: list, threshold=0.8):
    """Fuzzy match a word against a list of dishes"""
    matches = get_close_matches(word, dish_list, n=1, cutoff=threshold)
    return matches[0] if matches else None

def normalize_phrase_for_matching(phrase: str) -> str:
    """Normalize a phrase by handling variants in each word"""
    words = phrase.split()
    normalized_words = []
    
    for word in words:
        # Clean the word
        clean_word = word.strip(".,;!?").lower()
        # Apply variant mapping
        canonical_word = find_dish_variants(clean_word)
        # Apply number-to-letter normalization
        normalized_word = normalize_text_for_matching(canonical_word)
        normalized_words.append(normalized_word)
    
    return ' '.join(normalized_words)

def extract_dish(text: str):
    """Enhanced dish extraction with variant matching and fuzzy search"""
    
    # 1. IMPROVED: Check multi-word dishes with variant matching
    multi_word_dishes = [dish for dish in REAL_DISHES if ' ' in dish]
    sorted_multi_dishes = sorted(multi_word_dishes, key=len, reverse=True)
    
    # Normalize the input text
    normalized_input = normalize_phrase_for_matching(text)
    
    for dish in sorted_multi_dishes:
        normalized_dish = normalize_phrase_for_matching(dish)
        # Check if all words of the dish appear in the input
        dish_words = normalized_dish.split()
        if all(dish_word in normalized_input for dish_word in dish_words):
            return dish
    
    # 2. Check Arabic food map (existing functionality)
    for ar, en in ARABIC_FOOD_MAP.items():
        if ar in text:
            return en
    
    # 3. Check transliteration map (existing functionality)  
    for trans, en in TRANSLITERATION_MAP.items():
        if trans in text:
            return en
    
    # 4. NEW: Check for variants and normalize
    words = text.split()
    for word in words:
        clean_word = word.strip(".,;!?").lower()
        
        # Check if it's a known variant
        canonical_word = find_dish_variants(clean_word)
        
        # Direct match in our real dishes
        for dish in REAL_DISHES:
            if canonical_word == dish.lower():
                return dish
    
    # 5. NEW: Enhanced fuzzy matching on real dishes
    words = text.split()
    for word in words:
        clean_word = word.strip(".,;!?").lower()
        
        if clean_word not in GENERIC_DISH_WORDS:
            # Try fuzzy matching against our real dishes
            fuzzy_result = enhanced_fuzzy_match(clean_word, REAL_DISHES, threshold=0.75)
            if fuzzy_result:
                return fuzzy_result
    
    # 6. Fallback: spaCy noun extraction with fuzzy matching
    doc = nlp(text)
    for token in doc:
        if token.pos_ == "NOUN":
            word = token.text.lower()
            if word not in GENERIC_DISH_WORDS:
                # Check variants first
                canonical_word = find_dish_variants(word)
                
                # Try fuzzy matching
                fuzzy_result = enhanced_fuzzy_match(canonical_word, REAL_DISHES, threshold=0.7)
                if fuzzy_result:
                    return fuzzy_result
    
    return None

# -----------------------------
# MAIN LOGIC
# -----------------------------
@app.post("/extract_entities", response_model=QueryResponse)
def extract_entities(req: QueryRequest):
    text = normalize_text(req.text)
    
    # DEBUG: Print what we're working with
    print(f"DEBUG: Normalized text: '{text}'")
    
    # Extract basic entities
    cuisine = extract_cuisine(text)
    dishName = extract_dish(text)  # ← Extract dish regardless of cuisine
    placeName = extract_city(text)
    
    # Initialize
    minPrice = None
    maxPrice = None
    minRating = None
    maxRating = None
    sortBy = None
    
    # -----------------------------
    # EXTRACT PRICE RANGE FIRST
    # -----------------------------
    range_min, range_max = extract_price_range(text)
    if range_min and range_max:
        minPrice = range_min
        maxPrice = range_max
    
    # -----------------------------
    # EXTRACT ALL NUMBERS WITH CONTEXT
    # -----------------------------
    numbers_with_context = extract_all_numbers_with_context(text)
    
    for number, context, pos in numbers_with_context:
        
        # PRIORITY 1: Check if it's a RATING (étoiles, stars, etc.)
        if is_rating_context(context):
            minRating = number
            maxRating = number
            sortBy = "averageRating"
            continue  # Move to next number
        
        # PRIORITY 2: Check if it's a PRICE (dt, tnd, dinar, etc.)
        if is_price_context(context):
            # Skip if already handled by range
            if minPrice is not None and maxPrice is not None:
                continue
            
            direction = get_price_direction(context, text)
            
            if direction == 'min':
                minPrice = number
            elif direction == 'max':
                maxPrice = number
            else:  # max_fallback
                maxPrice = number
            continue  # Move to next number
        
        # If number has NO context (neither rating nor price), ignore it
    
    # -----------------------------
    # "WHERE" / SUGGESTIONS = SORT BY RATING
    # -----------------------------
    if contains_any(text, WHERE_KEYWORDS):
        sortBy = "averageRating"
    
    # -----------------------------
    # PROXIMITY = SORT BY DISTANCE (if supported by your app)
    # -----------------------------
    if contains_any(text, PROXIMITY_KEYWORDS):
        # You might want to set sortBy = "distance" if your Flutter app supports it
        # For now, we'll just ensure dishName doesn't get set to proximity words
        sortBy = "averageRating"  # or keep existing sortBy if already set
    
    # -----------------------------
    # BEST / TOP SORTING (if not already set by rating)
    # -----------------------------
    if sortBy is None and contains_any(text, BEST_KEYWORDS):
        sortBy = "averageRating"
    
    # -----------------------------
    # CHEAP = maxPrice constraint (tiered)
    # -----------------------------
    if maxPrice is None:
        if contains_any(text, CHEAPEST_KEYWORDS):
            # "Cheapest" = very budget (15 TND)
            maxPrice = 15
        elif contains_any(text, CHEAP_KEYWORDS):
            # "Cheap" = budget (25 TND)
            maxPrice = 25
    
    # -----------------------------
    # EXPENSIVE = minPrice constraint (tiered)
    # -----------------------------
    if minPrice is None:
        if contains_any(text, MOST_EXPENSIVE_KEYWORDS):
            # "Most expensive" = premium (50 TND+)
            minPrice = 50
        elif contains_any(text, EXPENSIVE_KEYWORDS):
            # "Expensive" = upscale (35 TND+)
            minPrice = 35
    
    # -----------------------------
    # CLEAN DISH (remove rating words if they slipped through)
    # -----------------------------
    if dishName and dishName.lower() in GENERIC_DISH_WORDS:
        dishName = None
    
    # -----------------------------
    # SEARCH MODE (MATCH FLUTTER LOGIC)
    # -----------------------------
    searchMode = "search"
    if any([
        minPrice is not None,
        maxPrice is not None,
        minRating is not None,
        maxRating is not None,
        cuisine is not None
    ]):
        searchMode = "filter"
    
    return QueryResponse(
        searchMode=searchMode,
        restoOrCategory=None,
        dishName=dishName,
        cuisine=cuisine,
        placeName=placeName,
        lat=None,
        lng=None,
        radius=None,
        minPrice=minPrice,
        maxPrice=maxPrice,
        minRating=minRating,
        maxRating=maxRating,
        sortBy=sortBy
    )
