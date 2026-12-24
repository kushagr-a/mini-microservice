import axios from "axios";

// Validate required environment variables at startup
const FASTAPI_BASE_URL = process.env.FASTAPI_URL;
const API_KEY = process.env.API_KEY;

if (!FASTAPI_BASE_URL || !API_KEY) {
    throw new Error(
        "Missing required environment variables. Please ensure FASTAPI_URL and API_KEY are set in the .env file."
    )
}

// Configure reusable Axios client for FastAPI communication
const fastApiClient = axios.create(
    {
        baseURL: FASTAPI_BASE_URL,
        headers: {
            "Content-Type": "application/json",
            "X-API-Key": API_KEY,
        },
        timeout: 5000, // 5 seconds timeout 
    }
)

/**
 * Fetch all products from the FastAPI microservice.
 *
 * @route   GET /api/products
 * @param   {import("express").Request} req
 * @param   {import("express").Response} res
 * @returns {Promise<import("express").Response>}
 */

export const getAllProducts = async (req, res) => {
    try {
        const { data } = await fastApiClient.get("/products/getAllProducts");
        const products = Array.isArray(data) ? data : [];

        // Return the fetched products to the client
        return res.status(200).json(
            {
                success: true,
                message: "Products fetched successfully",
                content: products.length,
                data: products
            }
        )

    } catch (error) {
        console.error("Error fetching products from FastAPI:", {
            message: error.message,
            status: error.response?.status,
            data: error.response?.data,
        });

        // 1. Upstream FastAPI responded with an error status (4xx / 5xx)
        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                message: "Failed to fetch products from upstream service",
                error: error.response.data,
            });
        }

        // 2. Request timed out (ECONNABORTED)
        if (error.code === "ECONNABORTED") {
            return res.status(504).json({
                success: false,
                message: "Upstream service request timed out",
            });
        }

        // 3. Network error or FastAPI service is unreachable
        return res.status(502).json({
            success: false,
            message: "Upstream service is currently unavailable",
        });
    }
}

// Fetch a single product by its ID from the FASTAPI microservice.
export const getProductById = async (req, res) => {
    try {
        const { product_id } = req.query;
        if (typeof product_id !== "string" || product_id.trim() === "") {
            return res.status(400).json({
                success: false,
                message: "A product_id query parameter is required",
            });
        }

        const { data } = await fastApiClient.get("/products/getProductById", {
            params: { product_id },
        });

        return res.status(200).json(
            {
                success: true,
                message: "Product fetched successfully",
                data
            }
        )

    } catch (error) {
        console.error("Error fetching product by ID from FastAPI:", {
            message: error.message,
            status: error.response?.status,
            data: error.response?.data,
        });

        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                message: "Failed to fetch product from upstream service",
                error: error.response.data,
            });
        }

        if (error.code === "ECONNABORTED") {
            return res.status(504).json({
                success: false,
                message: "Upstream service request timed out",
            });
        }

        return res.status(502).json({
            success: false,
            message: "Upstream service is currently unavailable",
        });
    }
}

// Delete a product by its ID from the FASTAPI microservice.
export const deleteProductById = async (req, res) => {
    try {
        const { product_id } = req.query;

        if (typeof product_id !== "string" || product_id.trim() === "") {
            return res.status(400).json({
                success: false,
                message: "A product_id query parameter is required",
            });
        }

        const { data } = await fastApiClient.delete("/products/deleteProductById", {
            params: { product_id },
        });

        return res.status(200).json(
            {
                success: true,
                message: "Product deleted successfully",
                data
            }
        )


    } catch (error) {
        console.error("Error deleting product by ID from FastAPI:", {
            message: error.message,
            status: error.response?.status,
            data: error.response?.data,
        });

        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                message: "Failed to delete product from upstream service",
                error: error.response.data,
            });
        }

        if (error.code === "ECONNABORTED") {
            return res.status(504).json({
                success: false,
                message: "Upstream service request timed out",
            });
        }

        return res.status(502).json({
            success: false,
            message: "Upstream service is currently unavailable",
        });
    }
}

// create product by sending a POST request to the FastAPI microservice.
export const createProduct = async (req, res) => {
    try {
        const { name, description, price, stock } = req.body ?? {};

        if (name == null || description == null || price == null) {
            return res.status(400).json({
                success: false,
                message: "Missing required fields: name, description, and price are required.",
            });
        }

        const { data } = await fastApiClient.post("/products/createProduct", {
            name,
            description,
            price,
            stock: stock ?? 0, // Default stock to 0 if not provided
        })

        return res.status(201).json(
            {
                success: true,
                message: "Product created successfully",
                data
            }
        )
    } catch (error) {
        console.error("Error creating product in FastAPI:", {
            message: error.message,
            status: error.response?.status,
            data: error.response?.data,
        });

        if (error.response) {
            return res.status(error.response.status).json({
                success: false,
                message: "Failed to create product in upstream service",
                error: error.response.data,
            });
        }

        if (error.code === "ECONNABORTED") {
            return res.status(504).json({
                success: false,
                message: "Upstream service request timed out",
            });
        }

        return res.status(502).json({
            success: false,
            message: "Upstream service is currently unavailable",
        });
    }
}