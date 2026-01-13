# MenuPro NLP API

A FastAPI-based Natural Language Processing API for Tunisian restaurant menu search and entity extraction.

## Project Structure

- `main.py` - Main FastAPI application with NLP processing logic
- `keywords_config.py` - Configuration file containing all keywords, mappings, and constants
- `menupro_menus_fedy.json` - Database of 500+ dish names with popularity counts
- `venv/` - Python virtual environment

## Features

- **Multi-language Support**: French, Arabic, English, Tunisian dialect
- **Dish Recognition**: Fuzzy matching with variant handling
- **Entity Extraction**: Prices, ratings, locations, cuisines
- **Dialect Processing**: Tunisian number-to-letter mappings (9→q, 7→h, etc.)

## API Endpoint

**POST /extract_entities**

Processes natural language queries and returns structured search parameters.

### Example Request
```json
{
  "text": "pizza pas cher à Tunis 5 étoiles"
}
```

### Example Response
```json
{
  "searchMode": "filter",
  "dishName": "pizza",
  "placeName": "Tunis",
  "maxPrice": 25,
  "minRating": 5,
  "sortBy": "averageRating"
}
```

## Recent Changes

- Extracted all keywords and constants to `keywords_config.py` for better code organization
- Improved code readability by separating configuration from business logic
- Maintained all existing functionality while making the codebase more maintainable

## Setup Instructions

### Prerequisites
- Python 3.12+
- pip

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd menupro_spacy_api
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Download spaCy language model:
```bash
python -m spacy download en_core_web_sm
```

5. Run the application:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## Dependencies

- FastAPI
- spaCy (en_core_web_sm model)
- Pydantic
- Python 3.12+

See `requirements.txt` for complete dependency list.