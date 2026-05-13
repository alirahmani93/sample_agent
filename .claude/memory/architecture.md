---
name: architecture-overview
description: Full-stack SPA architecture with React frontend and FastAPI backend
metadata:
  type: project
---

# Architecture

## Frontend
- **Framework**: React 19 + Vite 6
- **Language**: TypeScript (strict mode)
- **Build**: Vite with dev server proxying `/api` to backend

## Backend
- **Framework**: FastAPI
- **Language**: Python 3.12
- **Database**: Not yet (simple demo)
- **Features**: REST API endpoints

## Communication
- **Protocol**: REST API
- **Port Configuration**: 
  - Frontend dev: http://localhost:5173
  - Backend: http://127.0.0.1:8000
  - API proxy: `/api/*` → `http://127.0.0.1:8000/api/*`

## Project Type
- Simple single-page application (SPA)
- Demo application for fullstack time sync

## Time Handling
- Backend: UTC timestamps only
- Frontend: Local time display + UTC from backend
