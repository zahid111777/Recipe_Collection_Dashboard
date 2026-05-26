# 🍳 Recipe Collection Dashboard

An AI-powered full-stack application that helps home cooks track recipes, analyze cooking habits, plan meals intelligently, and gain data-driven insights about their kitchen. Built with FastAPI, Next.js, and multi-LLM support.

---

## ✨ Features

### 📋 Recipe Management
- Full CRUD operations with ingredients, nutrition data, tags, and favorites
- Advanced search, filter by cuisine/category/difficulty, and sorting
- Ingredient categorization (produce, dairy, meat, grains, spices, etc.)
- Cooking frequency tracking

### 📊 Analytics & Insights
- **Nutrition Radar**: Macro balance visualization vs. daily targets with gap detection alerts
- **Cooking Frequency**: Weekly bar charts showing trends over 12 weeks
- **Cost Tracking**: Average cost per meal + monthly trend line
- **Cuisine Diversity**: Shannon entropy score, stuck-in-rut detection, emoji cuisine map
- **Most Cooked**: Min-heap algorithm for efficient top-K analysis

### 🗓️ AI Meal Planning
- Intelligent 7-day meal plans generated from your recipe collection
- Multiple optimization criteria support
- Smart aggregated shopping lists with unit conversion
- LLM-powered aisle organization for shopping lists

### 🌾 Seasonal Intelligence
- JSON-based seasonal ingredient lookup by hemisphere and month
- Auto-matches recipes to in-season ingredients
- Intelligent recommendations for fresh, seasonal cooking

### 💡 AI-Powered Features
- **Weekly Summaries**: Personalized cooking insights and trends
- **Tonight's Suggestion**: Smart recipe recommendations based on history
- **Q&A Chat**: Natural language questions about your cooking data
- **Multi-LLM Fallback**: Automatic provider switching (Groq → OpenRouter → Gemini → OpenAI)

### 📄 Export
- PDF generation for meal plans and shopping lists
- Print-friendly formatted reports

### 👥 User Management
- Role-based access control (User, Admin)
- JWT authentication (access + refresh tokens)
- User settings and preferences
- Encrypted API key storage (Fernet AES-128)

---

## 🏗️ Project Structure

```
Recipe_Collection_Dashboard/
├── backend/                          # FastAPI application
│   ├── models/                       # SQLAlchemy ORM models
│   ├── schemas/                      # Pydantic validation schemas
│   ├── routers/                      # API route handlers
│   ├── services/                     # Business logic & algorithms
│   ├── data/                         # Static data (seasonal ingredients)
│   ├── main.py                       # Application entry point
│   ├── database.py                   # Database configuration
│   ├── requirements.txt              # Python dependencies
│   ├── seed_demo_user.py             # Demo data seeder
│   └── test_api.py                   # Integration test suite (38 tests)
│
├── frontend/                         # Next.js application
│   ├── src/
│   │   ├── app/                      # Next.js App Router pages
│   │   ├── components/               # React components
│   │   ├── hooks/                    # Custom React hooks
│   │   └── lib/                      # Utilities (API client, auth, helpers)
│   ├── package.json                  # Node.js dependencies
│   ├── tsconfig.json                 # TypeScript configuration
│   ├── next.config.ts                # Next.js configuration
│   └── README.md                     # Frontend documentation
│
├── run_server.py                     # Convenience launcher for backend
├── code_explainer.md                 # Detailed technical documentation
└── README.md                         # This file
```

---

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI 0.136.1 + Uvicorn 0.46.0
- **Database**: SQLite with SQLAlchemy 2.0 ORM
- **Authentication**: JWT (python-jose), bcrypt password hashing
- **AI/LLM**: Groq, OpenRouter, Gemini, OpenAI (with automatic fallback)
- **Data Processing**: Pandas, NumPy
- **Encryption**: Fernet (cryptography library)
- **PDF Generation**: ReportLab
- **HTTP Client**: httpx

### Frontend
- **Framework**: Next.js 16.2.6 (App Router) with React 19.2.4
- **Language**: TypeScript
- **Styling**: Tailwind CSS 4
- **State Management**: Zustand
- **Charts**: Recharts
- **HTTP Client**: Axios with JWT interceptor
- **Icons**: lucide-react

---

## 🚀 Getting Started

### Prerequisites
- Python 3.14+
- Node.js 18+ and npm
- Git

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/Recipe_Collection_Dashboard.git
cd Recipe_Collection_Dashboard
```

### 2. Backend Setup

```bash
# Create and activate Python virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# or
source .venv/bin/activate  # macOS/Linux

# Install Python dependencies
pip install -r backend/requirements.txt

# Create .env file in backend directory
cd backend
cp .env.example .env  # If available, or create manually
```

**Required `.backend/.env` variables:**
```
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
DATABASE_URL=sqlite:///./recipe_dashboard.db
FERNET_KEY=your-fernet-key-here

# At least one LLM provider required:
GROQ_API_KEY=your-groq-key
OPENROUTER_API_KEY=your-openrouter-key
GEMINI_API_KEY=your-gemini-key
OPENAI_API_KEY=your-openai-key
```

### 3. Seed Demo Data (Optional)
```bash
python backend/seed_demo_user.py
```

### 4. Start Backend Server
```bash
# Option 1: Using the convenience launcher
cd ..
python run_server.py
# Runs on http://localhost:8080

# Option 2: Direct with uvicorn
cd backend
uvicorn main:app --reload --port 8080
```

### 5. Frontend Setup

In a new terminal:
```bash
cd frontend
npm install
npm run dev
# Opens on http://localhost:3000
```

### 6. Access the Application
- Frontend: http://localhost:3000
- API Docs (Swagger): http://localhost:8080/docs
- ReDoc: http://localhost:8080/redoc

---

## 📝 Demo Credentials

Quick-start with pre-loaded demo data:

| Role | Email | Password |
|------|-------|----------|
| **Demo User** | `hamza.malik@demo.com` | `demo123` |
| **Admin** | `admin@test.com` | `test123` |

**Demo User Includes:**
- 10 recipes (Pakistani, Italian, Thai, American, Mexican, Japanese)
- 29 cooking logs across 12 weeks
- Active 7-day meal plan
- Categorized shopping list
- Favorites: Biryani, Karahi, Chapli Kebab, Aloo Paratha, Kheer

**To reset demo data:**
```bash
python backend/seed_demo_user.py
```

---

## 📚 API Documentation

Once the backend is running, explore the interactive API documentation:
- **Swagger UI**: http://localhost:8080/docs
- **ReDoc**: http://localhost:8080/redoc

### Main API Routes

| Prefix | Description |
|--------|-------------|
| `/auth` | Authentication (register, login, refresh token) |
| `/recipes` | Recipe CRUD, search, filters, favorites |
| `/cooking` | Cooking log tracking |
| `/analytics` | Frequency, nutrition, diversity, cost, seasonal |
| `/meal-plans` | AI meal plan generation |
| `/insights` | Weekly summaries, tonight's suggestion, Q&A |
| `/export` | PDF exports |
| `/settings` | User preferences and LLM provider management |
| `/admin` | Admin dashboard and user management |

---

## 🧪 Testing

Run the integration test suite:
```bash
cd backend
pytest test_api.py -v
```

The test suite covers all endpoints with 38 comprehensive tests.

---

## 📊 Database Schema

### Core Tables
- **users**: User accounts, roles, preferences, encrypted API keys
- **recipes**: Recipe details with nutrition data
- **ingredients**: Recipe ingredients with categories
- **cooking_logs**: Cooking history with ratings and costs
- **meal_plans**: Generated meal plans and shopping lists

All tables include timestamps and support cascade deletion for data integrity.

---

## 🔐 Security Features

- **JWT Authentication**: Secure token-based access with refresh mechanism
- **Password Hashing**: bcrypt with salt
- **Encrypted API Keys**: Fernet AES-128 encryption for provider keys
- **CORS Protection**: Configured for localhost:3000
- **Role-Based Access**: User and Admin permission levels
- **HTTPS Ready**: Prepared for production deployment

---

## 🤖 Multi-LLM Support

The application supports multiple LLM providers with intelligent fallback:

1. **Groq** (Primary) - `llama-3.3-70b-versatile`
2. **OpenRouter** - `meta-llama/llama-3-70b-instruct:free`
3. **Gemini** - `gemini-2.0-flash`
4. **OpenAI** - `gpt-4o-mini`

If one provider fails, the system automatically tries the next. Users can also set a preferred provider in settings.

---

## 🌐 Environment Configuration

### Backend Environment Variables
```bash
# Core
SECRET_KEY=your-secret-key
ALGORITHM=HS256
DATABASE_URL=sqlite:///./recipe_dashboard.db
FERNET_KEY=your-fernet-key

# LLM Providers (use at least one)
GROQ_API_KEY=***
OPENROUTER_API_KEY=***
GEMINI_API_KEY=***
OPENAI_API_KEY=***

# Optional
UVICORN_WORKERS=4
LOG_LEVEL=info
```

### Frontend Environment Variables
```bash
# Backend API URL (default: http://localhost:8080)
NEXT_PUBLIC_API_URL=http://localhost:8080
```

---

## 📦 Deployment

### Docker (Recommended for Production)
```bash
# Build and run with Docker Compose
docker-compose up --build
```

### Manual Deployment
1. Backend: Deploy to Heroku, Railway, or your preferred Python hosting
2. Frontend: Deploy to Vercel, Netlify, or your preferred Node.js host
3. Database: Consider migrating from SQLite to PostgreSQL for production
4. Environment Variables: Set all required variables in your hosting platform

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🆘 Troubleshooting

### Backend Won't Start
```bash
# Verify Python version
python --version  # Should be 3.14+

# Check dependencies
pip list | grep -i fastapi

# Reset database
rm backend/recipe_dashboard.db
python backend/seed_demo_user.py
```

### Frontend Won't Connect to Backend
- Verify backend is running on port 8080
- Check CORS is enabled (should be by default)
- Clear browser cache and localStorage

### LLM Provider Errors
- Verify API keys are correct in `.env`
- Check provider rate limits and quotas
- System will automatically fallback to next provider

---

## 📚 Additional Documentation

- [Code Explainer](./code_explainer.md) - Detailed technical breakdown
- [Frontend README](./frontend/README.md) - Frontend-specific documentation
- [Backend Tests](./backend/test_api.py) - API test examples

---

## 💬 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing documentation first
- Include error logs and steps to reproduce

---

**Happy cooking! 🍽️**
