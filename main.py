from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import books, borrowing, categories, health, products



app = FastAPI(
    title="Mi API Organizada",
    description="API de productos con estructura profesional",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(books.router)
app.include_router(borrowing.router)
app.include_router(categories.router)
app.include_router(health.router)
app.include_router(products.router)

@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "API funcionando correctamente"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
