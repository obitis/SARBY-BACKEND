from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import restaurants, items, orders  # <-- orders est ajouté ici

app = FastAPI(title="Sarby KDS API")

# La Douane (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"],
)

# Les Branchements
app.include_router(restaurants.router)
app.include_router(items.router)
app.include_router(orders.router) # <-- Et branché ici