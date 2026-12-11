from contextlib import asynccontextmanager

from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

from app.api.router import router
from app.database.session import create_db_tables
from app.database_sql import Database


@asynccontextmanager
async def lifespan_handler(app: FastAPI):
    await create_db_tables()
    yield


app = FastAPI(lifespan=lifespan_handler)
db = Database()


app.include_router(router)

@app.get("/health_check")
def health_check():
    return {"content": "Server running smoothly"}


@app.get("/scalar", include_in_schema=False)
def get_scalr_docs():
    return get_scalar_api_reference(openapi_url=app.openapi_url, title="Scalar API")


# @app.get("/shipment/latest")
# def get_latest_shipment():
#     id = max(shipments.keys())
#     return shipments[id]

# @app.get("/shipments")
# def get_all_shipments() -> dict[int, Any]:
#     return shipments

# @app.get("/shipments/{field}", response_model=ShipmentRead)
# def get_shipment_field(id: int, field: str) -> dict[str, Any]:
#     return {"field": shipments[id][field]}
