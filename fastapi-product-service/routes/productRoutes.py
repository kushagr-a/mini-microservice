from fastapi import APIRouter, Depends, HTTPException, Query
from bson import ObjectId
from pymongo.collection import Collection

from database import get_products_collection, products_collection
from models import (
    ProductCreate,
    ProductCreateResponse,
    ProductDeleteResponse,
    ProductResponse,
    ProductUpdate,
    ProductUpdateResponse
)

from auth import verify_api_key

product_router = APIRouter(prefix="/products", tags=["Products"], dependencies=[Depends(verify_api_key)])

#create a product
@product_router.post("/createProduct", response_model=ProductCreateResponse)
def create_product(product: ProductCreate, collection: Collection = Depends(get_products_collection)):

    try:
         # Convert Pydantic model into dictionary
         product_data = product.model_dump()

         # Insert the product into the MongoDB collection
         reesult = products_collection.insert_one(product_data)

         distructured_product = {
              "id": str(reesult.inserted_id),
              **product_data # ** unpacks the dictionary into key-value pairs e.g., "name": "Product Name", "description": "Product Description", "price": 100.0, "stock": 10 
         }

         # Return created product with its ID
         return{
              "message": "Product created successfully",
              "product": distructured_product
         }

    except Exception as e:
         print(f"Error creating product: {e}")
         raise HTTPException(
                status_code=500, detail="Error creating product"
            )

# Get all products
@product_router.get("/getAllProducts", response_model=list[ProductResponse])  # REST standard: /getAllProducts ki jagah sirf /
def get_all_products(
    skip: int = Query(0, ge=0, description="Records to skip"),
    limit: int = Query(10, ge=1, le=50, description="Max records to return"),
    collection: Collection = Depends(get_products_collection)
):
    try:
        # Pagination ke saath fetch karein taaki server overload na ho
        cursor = collection.find().skip(skip).limit(limit)
        products = []

        for doc in cursor:
            doc["id"] = str(doc.pop("_id"))
            doc["price"] = float(doc["price"])
            doc["stock"] = int(doc["stock"])
            products.append(doc)

        # Agar empty hai toh automatically [] return hoga (200 OK)
        return products

    except HTTPException:
        # Agar koi custom HTTPException raise ho toh use 500 mein na badlein
        raise
    except Exception as e:
        # Real production mein print() ki jagah logging library use hoti hai
        print(f"Database error: {e}")
        raise HTTPException(
            status_code=500, 
            detail="Internal server error while fetching products."
        )


# Get by Query Parameters Id
@product_router.get("/getProductById", response_model=ProductResponse)
def get_product_by_id(
    product_id: str = Query(..., description="ID of the product to fetch"),
    collection: Collection = Depends(get_products_collection)
):
    try:

        # validating Mongoose ObjectId 
        if not ObjectId.is_valid(product_id):
            raise HTTPException(
                status_code=400, 
                detail="Invalid product ID format."
            )

        # find the product by its ObjectId
        product = collection.find_one(
            {
                "_id": ObjectId(product_id)
            }
        )

        # check if product exists
        if not product:
            raise HTTPException(
                status_code=404, 
                detail="Product not found."
            )

        # convert MongoDB ID into string
        product["id"] = str(product.pop("_id"))  # this pop used to remove the _id field from the product dictionary and return it as a string in the response.

        return product

    except HTTPException:
        raise
    
    except Exception as e:
        print(f"Database error: {e}")
        raise HTTPException(
            status_code=500,
            detail="Internal server error while fetching product."
        )

# Delete a product by ID
@product_router.delete("/deleteProductById", response_model=ProductDeleteResponse)
def delete_product_by_id(
    product_id: str = Query(..., description="ID of the product to delete"),
    collection: Collection = Depends(get_products_collection)
):
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(product_id):
            raise HTTPException(
                status_code=400,
                detail="Invalid product ID format."
            )

        # if product exists, delete it
        result = collection.delete_one(
            {
                "_id": ObjectId(product_id)
            }
        )

        if result.deleted_count == 0:
            raise HTTPException(
                status_code=404,
                detail="Product not found."
            )

        # return a success message
        return {
            "message": "Product deleted successfully.",
            "Id": product_id    
        }

    except HTTPException:
        raise
    except Exception as e:
        print(f"Database error: {e}")
        raise HTTPException(
            status_code=500,
            detail="Internal server error while deleting product."
        )


# Update a product by ID
@product_router.put("/updateProductById", response_model=ProductUpdateResponse)
def update_product_by_id(
    product_update: ProductUpdate,
    product_id: str = Query(..., description = "ID of the product to update"),
    collection: Collection = Depends(get_products_collection)
):
    try:
        # Validate ObjectId
        if not ObjectId.is_valid(product_id):
            raise HTTPException(
                status_code=400,
                detail="Invalid product ID format."
            )

        # Convert Pydantic model into dictionary and filter out None values
        update_data = {k: v for k, v in product_update.model_dump().items() if v is not None}

        if not update_data:
            raise HTTPException(
                status_code=400,
                detail="No valid fields provided for update."
            )

        # Update the product in the collection
        result = collection.update_one(
            {"_id": ObjectId(product_id)},
            {"$set": update_data}
        )

        if result.matched_count == 0:
            raise HTTPException(
                status_code=404,
                detail="Product not found."
            )

        # Fetch the updated product
        updated_product = collection.find_one({"_id": ObjectId(product_id)})
        updated_product["id"] = str(updated_product.pop("_id"))

        return {
            "message": "Product updated successfully.",
            "product": updated_product
}
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"Database error: {e}")
        raise HTTPException(
            status_code=500,
            detail="Internal server error while updating product."
        )
