---
name: backend-agent-responsibilities
description: Clear definition of backend agent vs frontend agent scope
metadata:
  type: feedback
---

**Backend Agent handles:**
- API endpoint implementation and design
- Database/service layer logic
- Request validation and response schemas (Pydantic models)
- Testing all API endpoints
- Error handling in business logic
- Performance and async considerations

**Frontend Agent handles:**
- React/TypeScript UI components
- Styling and visual design
- API integration and data fetching
- Client-side state management
- User interaction handling
- Frontend testing (unit, integration)

**Why:** Clear separation of concerns ensures each agent focuses on their expertise domain and prevents conflicting changes or duplicate work.

**How to apply:** When a task involves both frontend and backend (e.g., "add a new feature"), backend agent implements the API and tests it, then hands off to frontend agent for UI implementation. Do not implement frontend components or styling.
