# TASK

Build a fullstack time application.

Features:
- frontend shows local current time
- backend returns UTC timestamp
- frontend fetches backend timestamp
- update frontend clock every second

---

# AGENTS

Use:
- .ai/agents/frontend_agent.md
- .ai/agents/backend_agent.md

---

# SKILLS

Frontend:
- .ai/skills/react.md

Backend:
- .ai/skills/fastapi.md
- .ai/skills/testing.md

---

# MEMORY

Use:
- .ai/memory/architecture.md
- .ai/memory/coding_standards.md
- .ai/memory/business_context.md

---

# WORKFLOWS

Frontend:
- .ai/workflows/create_frontend_feature.md

Backend:
- .ai/workflows/create_backend_endpoint.md

---

# REQUIREMENTS

Backend:
- FastAPI
- endpoint: GET /api/time
- response:
  {
    "timestamp": "<UTC ISO STRING>"
  }

Frontend:
- React + TypeScript
- display local browser time
- fetch backend timestamp
- clean UI
- auto refresh local clock every second

Testing:
- pytest
- test API status code
- test response schema

---

# OUTPUT

Generate:
- backend structure
- frontend structure
- tests
- package dependencies
- startup instructions