# System Architecture

## Overview
The Product Manager Agent Platform is a comprehensive solution for managing biomedical, genomic, clinical and health applications with compliance to local and global regulations.

## Components

### Frontend Applications
- **Mobile iOS**: Swift UI-based application
- **Mobile Android**: Kotlin-based application
- **Web Application**: Next.js-based application

### Backend Services
- **Microservice Control Plane (MCP)**: Orchestrates communication between services
- **FastAPI Services**: Handle business logic and API endpoints
- **GraphQL Layer**: Provides unified data querying interface
- **WebHook Handler**: Manages external integrations

### Database Layer
- **PostgreSQL**: Primary relational database for structured data
- **ChromaDB**: Vector database for semantic search and AI capabilities

### Compliance Engine
- **Regulation Management**: Handles local and global compliance requirements
- **Data Governance**: Ensures proper handling of sensitive biomedical data