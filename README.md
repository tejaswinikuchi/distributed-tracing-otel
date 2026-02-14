#  Distributed Tracing with OpenTelemetry Across Polyglot Microservices

---

##  Project Overview

This project implements a **production-ready polyglot microservices architecture** for an e-commerce order workflow.

The system is fully containerized using **Docker Compose** and instrumented with **OpenTelemetry**, exporting traces to **Jaeger** for distributed tracing and observability.

Each request is tracked end-to-end using a shared **W3C Trace ID**, enabling complete visibility across service boundaries.

---

##  Architecture

### **Services Included**

| Service | Language | Responsibility |
|----------|----------|----------------|
| **api-gateway** | Node.js | Entry point, request orchestration |
| **order-service** | Python (FastAPI) | Order processing & business logic |
| **inventory-service** | Python (FastAPI) | Inventory validation & reservation |
| **notification-service** | Node.js | Email notification simulation |
| **jaeger** | Docker Image | Distributed tracing backend |

---

### **Request Flow**

1. Client sends `POST /api/orders` to **API Gateway**
2. API Gateway calls:
   - Inventory Service
   - Order Service
   - Notification Service
3. All services propagate the same **Trace ID**
4. Jaeger collects and visualizes the full trace

---

##  Tech Stack

- **Node.js (Express)**
- **Python (FastAPI)**
- **OpenTelemetry SDK**
- **Jaeger (All-in-One)**
- **Docker & Docker Compose**
- **jq** (for trace analysis script)

---

##  Setup Instructions

### **1️ Clone the Repository**


git clone <repository-url>
cd distributed-tracing-otel

### **2️ Start the Entire Stack
docker-compose up -d --build


Wait until all services become healthy:

docker-compose ps


All 5 services should show healthy.

### **3️ Access Jaeger UI
http://localhost:16686

### ** Creating an Order
## Endpoint
POST http://localhost:8080/api/orders

## Request Body
{
  "userId": 101,
  "items": [
    {
      "sku": "SKU123",
      "quantity": 1,
      "price": 499
    }
  ],
  "email": "test@example.com"
}

## Response (201 Created)
{
  "orderId": "ORD-101",
  "status": "CREATED",
  "traceId": "9c780e05ef50ad31159ea13b3cadab8c"
}

## Observability Implementation
 Automatic Instrumentation

- HTTP Server spans

- HTTP Client spans

- Context propagation (W3C Trace Context)

- Standard HTTP attributes captured:

http.method

http.status_code

http.target

## Manual Instrumentation (Order Service)

### Custom span:

process_order


### Custom attributes:

- user.id

- order.id

## Custom event:

inventory_checked

## Error Handling (Inventory Failure Scenario)

If SKU is:

"OUT_OF_STOCK"


Expected behavior:

- API Gateway returns HTTP 400

- Inventory span marked with:

- error = true

- Root span reflects HTTP error status

## Trace Analysis Script

File:

analyze-traces.sh


This script queries Jaeger API and filters traces longer than a specified duration.

## Usage
./analyze-traces.sh 200
Example behavior:

./analyze-traces.sh 200 → prints slow trace IDs

./analyze-traces.sh 2000 → prints nothing if no traces exceed duration


## Environment Variables

See .env.example

Required variables:

- OTLP_EXPORTER_ENDPOINT

- SERVICE_NAME

- PORT

## Repository Structure
distributed-tracing-otel/
│
├── docker-compose.yml
├── submission.json
├── analyze-traces.sh
├── .env.example
├── README.md
│
├── api-gateway/
├── order-service/
├── inventory-service/
└── notification-service/

## Core Requirements Coverage

✔ Fully containerized with Docker Compose

✔ Health checks implemented for all services

✔ OTLP exporter configured for Jaeger

✔ Context propagation across services

✔ Custom span process_order

✔ Custom attributes & event

✔ Error span marking

✔ Executable trace analysis script

✔ submission.json included

✔ At least two distinct languages used

## Final Notes

This system demonstrates:

- Distributed tracing across polyglot services

- Production-grade observability practices

- Business-level span enrichment

- Error tracking through trace analysis

- Automated slow trace detection

Built for observability, debugging, and system resilience.