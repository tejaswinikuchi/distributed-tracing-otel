from tracing import setup_tracing
from fastapi import FastAPI, HTTPException
from opentelemetry import trace
from opentelemetry.trace import Status, StatusCode
import requests
import time

app = FastAPI()

# Initialize tracing
setup_tracing(app)

tracer = trace.get_tracer("order-service")


@app.get("/health")
def health():
    return {"status": "UP"}


@app.post("/orders/create")
def create_order(order: dict):
    with tracer.start_as_current_span("process_order") as span:
        try:
            user_id = order.get("userId")
            email = order.get("email")

            span.set_attribute("user.id", user_id)

            # Call inventory service
            inventory_response = requests.post(
                "http://inventory_service:8000/inventory/reserve",
                json=order
            )

            if inventory_response.status_code != 200:
                span.set_status(Status(StatusCode.ERROR))
                span.set_attribute("error", True)
                raise HTTPException(status_code=400, detail="Inventory reservation failed")

            span.add_event("inventory_checked")

            # Simulate slow business processing (500ms)
            time.sleep(0.5)

            order_id = f"ORD-{user_id}"
            span.set_attribute("order.id", order_id)

            # Call notification service
            requests.post(
                "http://notification_service:8000/notify",
                json={"orderId": order_id, "email": email}
            )

            span.set_status(Status(StatusCode.OK))

            return {
                "orderId": order_id,
                "status": "CREATED"
            }

        except Exception as e:
            span.record_exception(e)
            span.set_status(Status(StatusCode.ERROR))
            raise
