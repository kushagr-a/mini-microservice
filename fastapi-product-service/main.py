from fastapi import FastAPI

from routes.productRoutes import product_router


app = FastAPI(
    title="Product Service API Using FastAPI, MongoDB, and Node.js",
    description="This API allows you to manage products in a MongoDB database. You can create, read, update, and delete products using the endpoints provided.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)


app.include_router(product_router)

@app.get("/healthz")
def health_check():
    return{
        "status": "ok",
        "message": "Product Service API is running smoothly."
    }
