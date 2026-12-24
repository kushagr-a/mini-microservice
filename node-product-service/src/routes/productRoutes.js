import { Router } from "express";

import { createProduct, deleteProductById, getAllProducts, getProductById } from "../controller/productController.js";


const productRouter = Router();


productRouter.route("/getAllProducts").get(getAllProducts)

productRouter.route("/getProductById").get(getProductById)

productRouter.route("/deleteProductById").delete(deleteProductById)

productRouter.route("/createProduct").post(createProduct)

export default productRouter;