# API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
Uses Firebase Authentication. Include Firebase ID token in requests where needed.

---

## Endpoints

### Users

#### Create User
```http
POST /users/
```

**Request Body:**
```json
{
  "username": "string"
}
```

**Response:**
```json
{
  "id": 1,
  "username": "string"
}
```

#### Get User
```http
GET /users/{user_id}
```

---

### Profile

#### Get User Profile
```http
GET /users/{user_id}/profile
```

**Response:**
```json
{
  "id": 1,
  "user_id": 1,
  "skin_type": "oily",
  "skin_concerns": ["acne", "large pores"],
  "skin_goals": ["clear acne", "minimize pores"],
  "allergies": ["fragrance"],
  "medications": [],
  "updated_at": "2024-01-01T00:00:00"
}
```

#### Update Profile
```http
PUT /users/{user_id}/profile
```

**Request Body:**
```json
{
  "skin_type": "combination",
  "skin_concerns": ["acne", "redness"],
  "skin_goals": ["clear skin"],
  "allergies": ["fragrance", "essential oils"]
}
```

---

### Skin Logs

#### Create Log
```http
POST /users/{user_id}/logs
```

**Request Body:**
```json
{
  "condition_description": "Skin feeling less red today, one new pimple on chin",
  "mood": "good",
  "redness_level": 3,
  "breakout_count": 1,
  "dryness_level": 2,
  "irritation_level": 1,
  "products_used": ["cleanser", "moisturizer"]
}
```

#### Get Logs
```http
GET /users/{user_id}/logs?days=30
```

**Query Parameters:**
- `days` (optional): Number of days to retrieve (default: 30)

#### Analyze Progress
```http
GET /users/{user_id}/logs/analysis
```

**Response:**
```json
{
  "analysis": "Over the last 2 weeks, your logs show...",
  "logs_analyzed": 14
}
```

---

### Products

#### Add Product
```http
POST /users/{user_id}/products
```

**Request Body:**
```json
{
  "name": "CeraVe Hydrating Cleanser",
  "brand": "CeraVe",
  "category": "cleanser",
  "ingredients": [
    "water",
    "glycerin",
    "ceramides",
    "hyaluronic acid"
  ],
  "notes": "My daily cleanser"
}
```

**Response:**
```json
{
  "product": {
    "id": 1,
    "name": "CeraVe Hydrating Cleanser",
    "ingredients": ["water", "glycerin", "..."]
  },
  "ingredient_analysis": [
    {
      "ingredient": "glycerin",
      "status": "helpful",
      "info": {
        "description": "Humectant that hydrates..."
      }
    }
  ],
  "ai_analysis": "This cleanser is great for your oily, acne-prone skin..."
}
```

#### Get Products
```http
GET /users/{user_id}/products
```

---

### Routines

#### Create Routine
```http
POST /users/{user_id}/routines
```

**Request Body:**
```json
{
  "name": "Morning Routine",
  "routine_type": "AM",
  "steps": [
    {
      "product_name": "Gentle Cleanser",
      "category": "cleanser",
      "key_ingredients": ["glycerin", "ceramides"]
    },
    {
      "product_name": "Vitamin C Serum",
      "category": "serum",
      "key_ingredients": ["vitamin c", "hyaluronic acid"]
    }
  ]
}
```

**Response:**
```json
{
  "routine": {
    "id": 1,
    "name": "Morning Routine",
    "stacking_score": 8.5
  },
  "stacking_analysis": {
    "score": 8.5,
    "analysis": "Generally safe routine...",
    "positives": ["Includes sunscreen", "Good layering"],
    "concerns": [],
    "recommendations": []
  }
}
```

#### Build Personalized Routine
```http
POST /users/{user_id}/routines/build?budget=moderate
```

**Query Parameters:**
- `budget`: "budget" | "moderate" | "premium"

**Request Body:**
```json
{
  "preferences": {
    "vegan": true,
    "fragrance_free": true
  }
}
```

**Response:**
```json
{
  "routine_plan": "Morning Routine:\n1. Cleanser: ...\n2. Serum: ..."
}
```

---

### Chat

#### Send Message
```http
POST /chat
```

**Request Body:**
```json
{
  "user_id": 1,
  "message": "What's the best routine for oily skin?"
}
```

**Response:**
```json
{
  "response": "For oily skin, I recommend starting with..."
}
```

---

### OCR Processing

#### Process Image
```http
POST /ocr/process
```

**Request:**
- Form data with `file` (image) and `user_id`

**Response:**
```json
{
  "raw_text": "Ingredients: Water, Glycerin...",
  "document_type": "ingredient_list",
  "ingredients": ["water", "glycerin", "niacinamide"],
  "ai_analysis": "This product contains..."
}
```

---

### Ingredients

#### Lookup Ingredient
```http
GET /ingredients/{ingredient_name}
```

**Example:**
```http
GET /ingredients/niacinamide
```

**Response:**
```json
{
  "ingredient": "niacinamide",
  "info": {
    "category": "active",
    "benefits": ["oil control", "pore minimizing"],
    "concerns": [],
    "comedogenic_rating": 0,
    "description": "Vitamin B3 that helps..."
  }
}
```

---

## Error Responses

All endpoints may return these error codes:

### 400 Bad Request
```json
{
  "detail": "Error message describing what went wrong"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error occurred"
}
```

---

## Rate Limiting

- No rate limiting in development
- Production: 100 requests/minute per user

---

## Examples

### Complete User Flow

1. **Create User**
```bash
curl -X POST http://localhost:8000/users/ \
  -H "Content-Type: application/json" \
  -d '{"username": "johndoe"}'
```

2. **Update Profile**
```bash
curl -X PUT http://localhost:8000/users/1/profile \
  -H "Content-Type: application/json" \
  -d '{
    "skin_type": "oily",
    "skin_concerns": ["acne"],
    "skin_goals": ["clear skin"]
  }'
```

3. **Add Product**
```bash
curl -X POST http://localhost:8000/users/1/products \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Cleanser",
    "ingredients": ["water", "glycerin", "niacinamide"]
  }'
```

4. **Chat with Coach**
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "message": "Should I use retinol?"
  }'
```

---

## WebSocket Support (Future)

Real-time chat will be available via WebSocket:
```
ws://localhost:8000/ws/chat/{user_id}
```

