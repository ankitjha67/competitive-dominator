# Hackathon Speed Architecture & Web Playbook

## The 80/20 Stack (Ships fast, looks professional)

```
FRONTEND: React + Tailwind CSS + shadcn/ui (or Next.js for SSR)
BACKEND: FastAPI (Python) or Express (Node.js)
DATABASE: SQLite for demos, Supabase PostgreSQL for real persistence
AUTH: Clerk, Supabase Auth, or NextAuth (NEVER build your own in a hackathon)
DEPLOYMENT: Vercel (frontend) + Railway (backend) — both have free tiers
AI: Anthropic Claude API / OpenAI API with streaming responses
```

## Time-Boxed Hackathon Strategy

### If 24-hour hackathon:
```
HOUR 0-1: Read judging criteria. Define ONE core feature. Agree on stack.
HOUR 1-3: Backend API skeleton + database schema + auth setup.
HOUR 3-6: Core feature implemented end-to-end (API → Frontend → Working demo).
HOUR 6-8: Second feature or polishing first feature. Add demo data.
HOUR 8-10: Testing, bug fixes, edge cases.
HOUR 10-12: README, slides/presentation prep, deploy, practice demo.
HOUR 12: Submit with 30-min buffer. Never submit at the last second.

IF ONLY 12 HOURS: Cut in half. ONE feature, polished. That's it.
IF 48 HOURS: Add Day 2 for V2 features, comprehensive testing, video demo.
```

### If online challenge (1-2 weeks):
```
WEEK 1: Build MVP + core features + deploy + basic testing
WEEK 2: Polish, edge cases, documentation, video, stress test
```

## API Design (Fast + Correct)

```python
# FastAPI template — production-ready in 30 lines
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="[Project Name]", version="1.0.0")

class Item(BaseModel):
    name: str
    value: float
    
class ItemResponse(BaseModel):
    id: int
    name: str
    value: float
    created_at: datetime

@app.get("/health")
async def health():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}

@app.post("/items", response_model=ItemResponse)
async def create_item(item: Item):
    # Validate
    if item.value < 0:
        raise HTTPException(status_code=400, detail="Value must be non-negative")
    # Create (replace with actual DB)
    result = {"id": 1, **item.dict(), "created_at": datetime.utcnow()}
    return result

@app.get("/items/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int):
    # Fetch (replace with actual DB)
    if item_id < 1:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, "name": "Example", "value": 42.0, "created_at": datetime.utcnow()}
```

## Frontend Must-Haves (for judging)

```
JUDGES NOTICE IN 10 SECONDS:
□ Does it load fast? (<3 seconds)
□ Is there demo data showing value? (not empty states)
□ Is the layout clean and consistent?
□ Does the core action work on first try?

QUICK POLISH (30 minutes total):
□ Loading spinners for async operations
□ Error boundaries with user-friendly messages
□ Responsive (test on phone viewport)
□ Proper page title and favicon
□ Consistent color scheme (1 brand color + neutrals)
□ Smooth transitions (CSS transition: 0.2s ease)
```

## Database Design (Speed Over Perfection)

```
FOR HACKATHONS:
- SQLite for demos (zero setup, no server needed)
- Supabase for anything needing auth, realtime, or multi-user
- JSON file for prototype (yes, really — if it's just a demo)

SCHEMA RULES:
- Soft deletes (deleted_at) for user-facing data
- Timestamps on everything (created_at, updated_at)
- UUIDs for public-facing IDs
- Store money as integers (paise, cents) — never float
```

## Demo-Day Optimization

```
□ Pre-load demo data (judges should see value on page load)
□ "Try it yourself" button with pre-filled example inputs
□ One-click deploy that actually works (test the URL 10 min before judging)
□ Backup plan: Have screenshots/video ready in case live demo fails
□ 30-second elevator pitch rehearsed: Problem → Solution → Demo → Impact
```

## Auth Cheat Sheet

```python
# Option A: Supabase (fastest for hackathons)
from supabase import create_client
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
# Sign up, sign in, RLS policies — all built in

# Option B: JWT (DIY but fast)
from jose import jwt
from datetime import datetime, timedelta
def create_token(user_id: str) -> str:
    payload = {"sub": user_id, "exp": datetime.utcnow() + timedelta(hours=24)}
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

# Option C: API Key (simplest for API-only challenges)
from fastapi import Header, HTTPException
async def verify_key(x_api_key: str = Header(...)):
    if x_api_key != VALID_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")
```

## Deployment Checklist

```
□ Environment variables for ALL secrets (never hardcode)
□ CORS configured (whitelist your frontend domain)
□ Health check endpoint: GET /health → {"status": "ok"}
□ Error responses consistent: {"error": {"code": "...", "message": "..."}}
□ Deployment URL tested and accessible (not just "works on my machine")
□ README has EXACT setup steps that work from a clean clone
```
