from app.db.vector_store import search_similar

def query_memory(issue):
    return search_similar(issue)