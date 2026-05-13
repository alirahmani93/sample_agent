---
name: coding-standards
description: Code quality and style requirements for Python backend and TypeScript frontend
metadata:
  type: project
---

# Coding Standards

## Python (Backend)
- **Version**: Python 3.12+
- **Type Hints**: Mandatory on all functions and variables
- **Style**: Follow PEP 8
- **Testing**: pytest required for all endpoints
- **Models**: Use Pydantic for request/response schemas

## TypeScript (Frontend)
- **Mode**: Strict type checking enabled
- **Style**: Prefer functional components with hooks
- **Testing**: Unit tests for non-trivial components
- **Async**: Use async/await pattern

## General Guidelines
- Readable code over clever code
- Modular structure (separation of concerns)
- Avoid overengineering
- Prefer small, focused functions/components
- Clean component architecture on frontend
- Separated routes/services on backend

## Common Patterns
- **Backend Routes**: FastAPI endpoints with Pydantic validation
- **Backend Services**: Business logic separate from routes
- **Frontend Components**: Functional components with custom hooks for shared logic
- **API Integration**: Type-safe fetch wrappers
