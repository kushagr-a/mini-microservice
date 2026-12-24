import 'dotenv/config';
import express from 'express';
import productRouter from './routes/productRoutes.js';

const app = express();

const PORT = process.env.PORT || 3000;

app.use(express.json({ limit: '50kb' }));
app.use(express.urlencoded({ extended: true, limit: '50kb' }));

app.use("/api", productRouter)

app.get("/healtz", (req, res)=> {
    res.status(200).json(
        {
            success: true,
            message: "Server is healthy"
        }
    )
})

app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
})