Prompt Helper Chatbot
A production-ready, full-stack AI chatbot designed to optimize user prompts. It features a Dual-Model Architecture that intelligently routes tasks between a Lightweight Model (Mistral-7B via Hugging Face) for simple edits and an Advanced Model (Simulated via complex system prompts) for heavy reasoning, all running on a Free Tier infrastructure.

🚀 Tech Stack
Backend: Python (FastAPI), SQLAlchemy, Pydantic

Frontend: Next.js 14 (App Router), TypeScript, Tailwind CSS

Database: PostgreSQL (via Supabase)

AI Engine: Hugging Face Inference API (Mistral-7B-Instruct)

Orchestration: Custom Complexity Router (Simple vs. Complex logic)

📂 Project Structure
Plaintext
prompt-helper-chatbot/
├── backend/                  # FastAPI Application
│   ├── app/
│   │   ├── api/              # API Endpoints
│   │   ├── core/             # Config & Database Connection
│   │   ├── models/           # SQLAlchemy Database Models
│   │   ├── services/         # Business Logic (Router, LLM Engine)
│   │   └── schemas/          # Pydantic Data Models
│   ├── .env                  # Environment Variables (Secrets)
│   └── requirements.txt      # Python Dependencies
├── frontend/                 # Next.js Application
│   ├── src/
│   │   ├── app/              # App Router Pages
│   │   ├── components/       # React Components
│   │   └── lib/              # API Utils
│   └── public/               # Static Assets
└── docker-compose.yml        # Container Orchestration
🛠️ Setup & Installation

1. Prerequisites
Python 3.10+
Node.js 18+
Git
Supabase Account (Free Tier)
Hugging Face Account (Free Tier)

2. Backend Setup
Navigate to the backend folder:

Bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

3. Environment Configuration
Create a .env file in the backend/ directory (or root, depending on your setup preference) with the following credentials:

Ini, TOML
# App Config
PROJECT_NAME="Prompt Helper Chatbot"
API_V1_STR="/api/v1"

# Database (Supabase)
# Replace [PASSWORD] with your actual DB password
DATABASE_URL="postgresql://postgres.[YOUR-USER]:[YOUR-PASSWORD]@aws-0-us-east-1.pooler.supabase.com:6543/postgres"

# AI Provider (Hugging Face Free Tier)
HUGGINGFACE_API_KEY="hf_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

4. Database Initialization
Run the migration script to create the tables in Supabase:

Bash
# Ensure you are in /backend
python init_db.py
(Note: If init_db.py was deleted, ensure app.models.prompt is imported in your main app startup to trigger auto-creation).

5. Frontend Setup
Navigate to the frontend folder:

Bash
cd ../frontend
npm install
🏃‍♂️ Running the Application
Start the Backend
Bash

# In /backend terminal
uvicorn app.main:app --reload
API URL: http://127.0.0.1:8000

Swagger Docs: http://127.0.0.1:8000/docs

Start the Frontend
Bash

# In /frontend terminal
npm run dev
UI URL: http://localhost:3000

🧠 Core Logic: The Router
The system uses a Router service to classify prompts before sending them to the LLM.
Input Analysis: Checks prompt length and keywords (e.g., "json", "code", "step-by-step").

Routing:
Simple: routed to a "Grammar & Clarity" system prompt.

Complex: routed to a "Senior Prompt Engineer" system prompt (Chain-of-Thought).

Execution: Calls the Hugging Face Inference API with specific temperature settings based on complexity.
