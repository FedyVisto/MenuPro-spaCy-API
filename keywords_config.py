# Keywords and Configuration Constants for MenuPro NLP API

# -----------------------------
# TUNISIAN DIALECT MAPPINGS
# -----------------------------

# Tunisian number-to-letter mappings (common in dialect)
NUMBER_TO_LETTER_MAP = {
    '9': 'q',  # ق
    '7': 'h',  # ح
    '3': 'a',  # ع
    '8': 'gh', # غ
    '5': 'kh', # خ
    '2': 'a',  # ء/أ
    '6': 't',  # ط
    '4': 'th'  # ث
}

# Common spelling variations and Arabic mappings
DISH_VARIANTS = {
    # Makloub variations
    "ma9loub": "makloub",
    "ma9lub": "makloub", 
    "maqlub": "makloub",
    "مقلوب": "makloub",
    
    # Escalope variations
    "scalope": "escalope",
    "escalop": "escalope",
    "eskalop": "escalope",
    "اسكالوب": "escalope",
    "سكالوب": "escalope",
    
    # Pizza variations
    "pitsa": "pizza",
    "bitza": "pizza",
    "بيتزا": "pizza",
    "بيزا": "pizza",
    
    # Chawarma variations
    "chawarma": "chawarma",
    "shawarma": "chawarma", 
    "chawrma": "chawarma",
    "shawrma": "chawarma",
    "شاورما": "chawarma",
    
    # Burger variations
    "borgir": "burger",
    "برجر": "burger",
    
    # Sandwich variations
    "sandwish": "sandwich",
    "sandwitch": "sandwich",
    "ساندويش": "sandwich",
    
    # Salade variations
    "salad": "salade",
    "سلطة": "salade",
    
    # Ojja variations
    "oja": "ojja",
    "عجة": "ojja",
    
    # Brik variations
    "brick": "brik",
    "بريك": "brik",
    
    # Couscous variations
    "kosksi": "couscous",
    "kuskus": "couscous",
    "كسكسي": "couscous",
    
    # Tacos variations
    "takos": "tacos",
    "تاكوس": "tacos",
    
    # Nuggets variations
    "nagets": "nuggets",
    "nugits": "nuggets",
    
    # Cordon bleu variations
    "kordon": "cordon",
    "cordon blue": "cordon bleu",
    "kordon bleu": "cordon bleu"
}

# -----------------------------
# SEARCH KEYWORDS
# -----------------------------

CURRENCY_KEYWORDS = [
    "dt", "tnd", "dinar", "dinars", "دينار"
]

RATING_KEYWORDS = [
    "étoile", "étoiles", "etoile", "etoiles", "star", "stars", "rating", "note", "نجمة", "نجوم"
]

MIN_PRICE_KEYWORDS = [
    "plus de", "plus que", "supérieur à", "au-dessus de", "more than", "over", "above", "أكثر من", "فوق"
]

MAX_PRICE_KEYWORDS = [
    "moins de", "moins que", "inférieur à", "en dessous de", "under", "less than", "below", "أقل من", "تحت"
]

# Cheap/Expensive keywords with price implications
CHEAP_KEYWORDS = [
    "pas cher", "رخيص", "rkhis", "r5is", "bon marché", "budget"
]

CHEAPEST_KEYWORDS = [
    "arkhes", "ar5es", "الأرخص"  # Superlative = even lower price
]

EXPENSIVE_KEYWORDS = [
    "cher", "غالي", "ghali", "expensive"
]

MOST_EXPENSIVE_KEYWORDS = [
    "aghla", "a8la", "الأغلى", "plus cher", "très cher"
]

# "Where" = sort by rating
WHERE_KEYWORDS = [
    "وين", "win", "chnowa a7sen", "شنوة أحسن", "a7sen", "أحسن",
    "suggestions", "اقتراحات", "i9tira7at"
]

# Proximity keywords (indicate user wants nearby results)
PROXIMITY_KEYWORDS = [
    "proche", "près", "pres", "near", "nearby", "close", "around", 
    "قريب", "9rib", "autour", "dans le coin", "coin"
]

BEST_KEYWORDS = [
    "best", "meilleur", "meilleure", "top", "الأفضل"
]

# -----------------------------
# DISH CATEGORIES
# -----------------------------

# Tunisian dishes
TUNISIAN_DISHES = [
    "kafteji", "makloub", "chapati", "mlawi", "fricassé",
    "lablabi", "ojja", "brik", "brika", "tabouna", "kaskrout"
]

# Multi-word dishes (check these first before single word extraction)
MULTI_WORD_DISHES = [
    "spaghetti fruit de mer",
    "spaghetti fruits de mer", 
    "pasta fruit de mer",
    "pasta fruits de mer",
    "spaghetti bolognaise",
    "spaghetti carbonara",
    "pizza margherita",
    "pizza quatre saisons",
    "pizza 4 saisons",
    "pizza regina",
    "pizza napolitaine",
    "salade césar",
    "salade caesar",
    "salade mixte",
    "salade tunisienne",
    "cordon bleu",
    "escalope milanaise",
    "escalope viennoise",
    "escalope panée",
    "poulet grillé",
    "poisson grillé",
    "fruit de mer",
    "fruits de mer",
    "couscous royal",
    "couscous agneau",
    "couscous poulet",
    "tajine agneau",
    "tajine poulet",
    "plat du jour"
]

# Arabic food map (with variants)
ARABIC_FOOD_MAP = {
    # Pizza variants
    "بيتزا": "pizza",
    "بيزا": "pizza",
    
    # Couscous variants
    "كسكسي": "couscous",
    "كسكروط": "couscous",
    
    # Kaskrout (Tunisian sandwich)
    "كسكروت": "kaskrout",
    
    # Shawarma
    "شاورما": "shawarma",
    
    # Others
    "برجر": "burger",
    "باستا": "pasta",
    "سوشي": "sushi",
}

# Latin transliteration map
TRANSLITERATION_MAP = {
    "pitsa": "pizza",
    "kosksi": "couscous",
    "kaskrout": "kaskrout",
    "chawarma": "shawarma",
    "shawrma": "shawarma",
}

# -----------------------------
# CUISINE CATEGORIES
# -----------------------------

CUISINE_MAP = {
    "طاليانية": "italian",
    "talyaniya": "italian",
    "italien": "italian",
    "italienne": "italian",
    "italian": "italian",
    
    "français": "french",
    "francais": "french",
    "french": "french",
    
    "japonais": "japanese",
    "japonaise": "japanese",
    "japanese": "japanese",
    
    "chinois": "chinese",
    "chinoise": "chinese",
    "chinese": "chinese",
    
    "tunisien": "tunisian",
    "tunisienne": "tunisian",
    "tunisian": "tunisian",
    
    "américain": "american",
    "americain": "american",
    "american": "american",
    
    "mexicain": "mexican",
    "mexicaine": "mexican",
    "mexican": "mexican",
    
    "indien": "indian",
    "indienne": "indian",
    "indian": "indian",
    
    "libanais": "lebanese",
    "libanaise": "lebanese",
    "lebanese": "lebanese",
    
    "turc": "turkish",
    "turque": "turkish",
    "turkish": "turkish"
}

# -----------------------------
# LOCATION DATA
# -----------------------------

TUNISIA_CITIES = [
    "Tunis", "tunis", "tounes",  # Tunis + dialect variant
    "Sousse", "sousse", "soussi", "soussa",  # Sousse + variants including soussa
    "Sfax", "sfax",
    "Bizerte", "bizerte",
    "Nabeul", "nabeul",
    "Ariana", "ariana",
    "Ben Arous", "ben arous",
    "Manouba", "manouba",
    "Monastir", "monastir"
]

# Location nicknames mapping
LOCATION_MAP = {
    # Tunis neighborhoods
    "centre ville": "Tunis",
    "lac": "Tunis",
    "berges": "Tunis",
    "berges du lac": "Tunis",
    "menzah": "Tunis",
    "gammarth": "Tunis",
    "medina": "Tunis",
    
    # Sousse neighborhoods
    "port el kantaoui": "Sousse",
    "kantaoui": "Sousse",
    "el kantaoui": "Sousse",
    "sousse nord": "Sousse",
    "sousse sud": "Sousse",
    "sousse medina": "Sousse",
    "riadh": "Sousse",
    "cite riadh": "Sousse",
    "hammam sousse": "Sousse",
    "enfidha": "Sousse",
    "bouficha": "Sousse",
    "ennasr": "Sousse",
    
    # Sfax neighborhoods
    "sfax medina": "Sfax",
    "sfax nord": "Sfax",
    "sfax sud": "Sfax",
    "thyna": "Sfax",
    "kerkennah": "Sfax",
}

# -----------------------------
# GENERIC WORDS TO EXCLUDE
# -----------------------------

GENERIC_DISH_WORDS = [
    "resto", "restaurant", "restaurants", "place", "spot",
    "étoile", "étoiles", "star", "stars",
    "cher", "bon", "marché", "budget", "très",  # Price-related words
    "رخيص", "غالي", "rkhis", "r5is", "ghali",  # Arabic price words
    "arkhes", "ar5es", "الأرخص", "a5les",  # Cheapest (superlative)
    "aghla", "a8la", "الأغلى",  # Most expensive (superlative)
    # Location/proximity words
    "proche", "près", "pres", "near", "nearby", "close", "around", "قريب", "9rib",
    # City names (to prevent extraction as dishes)
    "tunis", "tounes", "sousse", "soussa", "sfax", "bizerte", "nabeul","ariana", "monastir", "manouba",
    # Cuisine words (all variants)
    "italien", "italienne", "italian",
    "français", "francais", "french",
    "japonais", "japonaise", "japanese",
    "chinois", "chinoise", "chinese",
    "tunisien", "tunisienne", "tunisian",
    "américain", "americain", "american",
    "mexicain", "mexicaine", "mexican",
    "indien", "indienne", "indian",
    "libanais", "libanaise", "lebanese",
    "turc", "turque", "turkish",
    "طاليانية", "talyaniya"
]

# -----------------------------
# REGEX PATTERNS
# -----------------------------

# Range detection patterns
RANGE_PATTERNS = [
    r"entre (\d+) et (\d+)",      # French
    r"between (\d+) and (\d+)",   # English
    r"من (\d+) إلى (\d+)",        # Arabic
    r"(\d+) to (\d+)",             # English short
    r"(\d+)-(\d+)"                 # Hyphen format
]