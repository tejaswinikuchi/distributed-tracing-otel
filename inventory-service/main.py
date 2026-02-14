from tracing import setup_tracing
from fastapi import FastAPI, HTTPException
from opentelemetry import trace

setup_tracing("inventory-service")

app = FastAPI()

tracer = trace.get_tracer("inventory-service")

@app.get("/health")
def health():
    return {"status": "UP"}

@app.post("/inventory/reserve")
def reserve_inventory(order: dict):
    with tracer.start_as_current_span("reserve_inventory") as span:
        try:
            sku = order.get("items", [{}])[0].get("sku")

            if sku == "OUT_OF_STOCK":
                span.set_status(trace.StatusCode.ERROR)
                span.set_attribute("error", True)
                raise HTTPException(status_code=400, detail="Out of stock")

            span.set_status(trace.StatusCode.OK)

            return {"status": "reserved"}

        except Exception as e:
            span.set_status(trace.StatusCode.ERROR)
            span.record_exception(e)
            raise
