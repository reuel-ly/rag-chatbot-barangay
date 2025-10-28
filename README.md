RAG:
	turn on api: uv run uvicorn main:app
	turn on ingest: npx inngest-cli@latest dev -u http://127.0.0.1:8000/api/inngest --no-discovery
	turn on qdrant: docker run -d --name qdrantDB -p 6333:6333 -v "$(pwd)/qdrant_storage:/qdrant/storage" qdrant/qdrant