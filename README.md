# Company Name Generator

A web application that generates company names based on user input, checks domain availability/pricing via Namecheap, and searches for existing similar companies using Brave Search API.

## Architecture

```
┌─────────────────┐     ┌─────────────────┐
│   React App     │────▶│   FastAPI       │
│   (Vite + TS)   │◀────│   Backend       │
└─────────────────┘     └────────┬────────┘
                                 │
                    ┌────────────┼────────────┐
                    ▼            ▼            ▼
              ┌─────────┐  ┌──────────┐  ┌────────┐
              │ OpenAI  │  │Namecheap │  │ Brave  │
              │   API   │  │   API    │  │ Search │
              └─────────┘  └──────────┘  └────────┘
```

## Setup

### Backend

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Copy the example environment file and fill in your API keys:
   ```bash
   cp .env.example .env
   ```

4. Configure your `.env` file:
   ```
   OPENAI_API_KEY=sk-...
   NAMECHEAP_API_USER=...
   NAMECHEAP_API_KEY=...
   NAMECHEAP_USERNAME=...
   NAMECHEAP_CLIENT_IP=...
   BRAVE_API_KEY=...
   ```

5. Run the backend server:
   ```bash
   uvicorn app.main:app --reload
   ```

   The API will be available at `http://localhost:8000`

### Frontend

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

   The app will be available at `http://localhost:5173`

## Usage

1. **Enter Company Information**: Provide details about your company including description, vision, target markets, and associated words (at least one required).

2. **Generate Word Roots**: The AI analyzes your input and generates relevant word roots that can be used to create company names.

3. **Edit Word Roots**: Review, add, remove, or modify the generated word roots.

4. **Configure Options**: Set name generation parameters (syllables, length, gibberish), domain preferences (extensions, max price), and search settings.

5. **Generate Names**: Generate company names based on the configured word roots.

6. **Check Domains**: Domain availability and pricing is automatically checked for each generated name.

7. **Search for Similar Companies**: Click the search button to find existing companies with similar names and calculate similarity scores.

8. **Review Results**: Names are displayed with available domains, prices, and similarity scores. High-risk names (similar to existing companies) are highlighted.

## API Endpoints

- `POST /api/generate/roots` - Generate word roots from company input
- `POST /api/generate/names` - Generate company names from word roots
- `POST /api/domains/check` - Check domain availability and pricing
- `POST /api/search/companies` - Search for existing companies

## Running Tests

```bash
cd backend
pytest -v
```

## Tech Stack

- **Frontend**: React, Vite, TypeScript
- **Backend**: Python, FastAPI, Pydantic
- **APIs**: OpenAI (GPT-4, Embeddings), Namecheap, Brave Search
