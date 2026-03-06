# Web/App Challenge Playbook

## Hackathon Speed Architecture

### The 80/20 Stack (Ships fast, looks professional)
- **Frontend:** React + Tailwind CSS + shadcn/ui (or Next.js for SSR)
- **Backend:** FastAPI (Python) or Express (Node.js)
- **Database:** SQLite for demos, PostgreSQL for production
- **Auth:** Clerk, Auth0, or Supabase Auth (don't build your own)
- **Deployment:** Vercel (frontend) + Railway/Render (backend)
- **AI:** Anthropic API / OpenAI API with streaming responses

### Project Structure (Full-Stack)
```
project/
├── frontend/
│   ├── src/
│   │   ├── components/     # Reusable UI components
│   │   ├── pages/          # Route pages
│   │   ├── hooks/          # Custom hooks
│   │   ├── lib/            # Utilities, API client
│   │   └── App.tsx
│   └── package.json
├── backend/
│   ├── app/
│   │   ├── main.py         # FastAPI app
│   │   ├── routes/         # API endpoints
│   │   ├── models/         # Data models
│   │   ├── services/       # Business logic
│   │   └── config.py       # Configuration
│   └── requirements.txt
├── docker-compose.yml
├── README.md
└── .env.example
```

### API Design Principles
1. RESTful endpoints with proper HTTP verbs
2. Consistent error response format: `{"error": {"code": "...", "message": "..."}}`
3. Pagination for list endpoints: `?page=1&limit=20`
4. Input validation at the API layer (Pydantic models / Zod schemas)
5. API versioning: `/api/v1/...`
6. Health check endpoint: `GET /health`

### Frontend Must-Haves for Judging
- Loading spinners / skeleton screens
- Error boundaries with user-friendly messages
- Responsive design (judges may test on mobile)
- Dark/light mode (easy win with Tailwind)
- Smooth animations/transitions (framer-motion or CSS transitions)
- Favicon, title, meta tags set properly

### Demo-Day Optimization
- Pre-load demo data so judges see value immediately
- Add a "Try it yourself" button with pre-filled example inputs
- Include a 30-second video walkthrough or GIF in README
- Deploy to a custom domain if possible (looks more professional)
- Test the deployment URL 10 minutes before judging

---

## Real-Time Features (Differentiators)
- **WebSocket:** For live updates, collaborative features, chat
- **Server-Sent Events:** For one-way streaming (AI responses)
- **Optimistic Updates:** UI updates before server confirms
- **Polling Fallback:** When WebSocket isn't available

---

## Database Design Quick Reference

### When to Use What
| Need | Solution |
|------|----------|
| Simple key-value | Redis or in-memory dict |
| Relational data | PostgreSQL or SQLite |
| Full-text search | PostgreSQL FTS or Elasticsearch |
| Vector similarity | pgvector, Pinecone, Chroma |
| Time series | TimescaleDB or InfluxDB |
| Document store | MongoDB or PostgreSQL JSONB |
| Just a demo | SQLite or JSON file |

### Schema Design for Speed
- Denormalize for read-heavy workloads (competitions usually are)
- Index columns used in WHERE, JOIN, ORDER BY
- Use UUID for primary keys if generating IDs client-side
- Add `created_at` and `updated_at` timestamps to every table
- Soft delete (`deleted_at`) instead of hard delete

---

## Authentication Cheat Sheet (Pick ONE)

### Option A: Supabase (Best for hackathons)
```javascript
import { createClient } from '@supabase/supabase-js'
const supabase = createClient(SUPABASE_URL, SUPABASE_KEY)
// Sign up, sign in, RLS policies — all built in
```

### Option B: JWT (DIY but fast)
```python
from jose import jwt
from datetime import datetime, timedelta

def create_token(user_id: str) -> str:
    payload = {"sub": user_id, "exp": datetime.utcnow() + timedelta(hours=24)}
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")
```

### Option C: API Key (Simplest for API-only challenges)
```python
from fastapi import Header, HTTPException

async def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != VALID_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")
```

---

## Performance Optimization Quick Wins
1. **Compress responses:** gzip middleware (usually built-in)
2. **Cache static assets:** Set Cache-Control headers
3. **Lazy load images:** `loading="lazy"` attribute
4. **Code splitting:** Dynamic imports for routes
5. **CDN for static files:** Cloudflare or similar
6. **Database connection pooling:** Don't create new connections per request
7. **Async operations:** Don't block the event loop
