import "./tracing.js";
import express from "express";
import fetch from "node-fetch";
import { trace } from "@opentelemetry/api";

const app = express();
const PORT = 8080;

app.use(express.json());

app.get("/health", (req, res) => {
  res.status(200).json({ status: "UP" });
});

app.post("/api/orders", async (req, res) => {
  try {
    const response = await fetch(
      "http://order_service:8000/orders/create",
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(req.body)
      }
    );

    if (!response.ok) {
      return res.status(response.status).json({ error: "Order creation failed" });
    }

    const data = await response.json();

    // Get current active span safely
    const activeSpan = trace.getActiveSpan();
    const traceId = activeSpan
      ? activeSpan.spanContext().traceId
      : null;

    res.status(201).json({
      ...data,
      traceId: traceId
    });

  } catch (error) {
    console.error("Gateway error:", error);
    res.status(500).json({ error: "Order creation failed" });
  }
});

app.listen(PORT, () => {
  console.log(`API Gateway running on port ${PORT}`);
});
