import "./tracing.js";
import express from "express";
import { trace } from "@opentelemetry/api";

const app = express();
const PORT = 8000;

app.use(express.json());

app.get("/health", (req, res) => {
  res.status(200).json({ status: "UP" });
});

app.post("/notify", async (req, res) => {
  const tracer = trace.getTracer("notification-service");

  await tracer.startActiveSpan("send_notification", async (span) => {
    try {
      const { orderId, email } = req.body;

      span.setAttribute("order.id", orderId);
      span.setAttribute("user.email", email);

      await new Promise(resolve => setTimeout(resolve, 100));

      span.end();
      res.status(200).json({ status: "Notification sent" });

    } catch (error) {
      span.recordException(error);
      span.setStatus({ code: 2 });
      span.end();
      res.status(500).json({ error: "Notification failed" });
    }
  });
});

app.listen(PORT, () => {
  console.log(`Notification Service running on port ${PORT}`);
});
