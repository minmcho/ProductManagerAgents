# Web Application (Next.js)

This is the web component of the Product Manager Agent Platform, built using Next.js with TypeScript.

## Features
- Comprehensive dashboard for product management
- Biomedical data visualization
- Genomic data analysis tools
- Clinical trial management
- Compliance monitoring
- Secure data handling

## Architecture
- Next.js 14+ with App Router
- TypeScript for type safety
- Tailwind CSS for styling
- Apollo Client for GraphQL integration
- Shadcn/ui for accessible components

## Requirements
- Node.js 18+
- npm or yarn
- Git

## Setup Instructions
1. Clone the repository
2. Navigate to the web/nextjs directory
3. Install dependencies: `npm install`
4. Create a .env file with required environment variables
5. Run the development server: `npm run dev`

## Environment Variables
- DATABASE_URL: PostgreSQL connection string
- NEXTAUTH_SECRET: Secret for authentication
- NEXT_PUBLIC_GRAPHQL_ENDPOINT: GraphQL endpoint URL
- CHROMADB_URL: ChromaDB connection string