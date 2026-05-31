# ☕ Cafe Inventory Backend

A production-style backend system for café operations built using **Flask**, **PostgreSQL**, **Docker**, **NGINX**, and **Gemini Vision AI**.

## Features

* Order Management
* Billing & Invoice Generation
* Inventory Management
* AI-Powered Inventory Recognition using Gemini Vision
* PostgreSQL Persistence
* Dockerized Deployment
* NGINX Load Balancing
* Global Logging
* DTO → Service → Repository Architecture

---

# Architecture

```text
Client
   │
   ▼
NGINX Load Balancer
   │
   ├──────── Flask Instance 1
   │
   └──────── Flask Instance 2
   |
   └──────── Flask Instance 3
              │
              ▼
         PostgreSQL
              │
              ▼
      Gemini Vision API
```

---

# Tech Stack

| Category         | Technology    |
| ---------------- | ------------- |
| Backend          | Flask         |
| Database         | PostgreSQL    |
| ORM              | SQLAlchemy    |
| Validation       | Pydantic      |
| Migrations       | Flask-Migrate |
| AI Vision        | Gemini Vision |
| Containerization | Docker        |
| Reverse Proxy    | NGINX         |
| WSGI Server      | Gunicorn      |
| Package Manager  | UV            |

---

# Features

## Order Management

Track order lifecycle:

```text
pending → preparing → done
```

Capabilities:

* Create orders
* Retrieve orders
* Update order status
* Automatic order total calculation

---

## Billing & Invoice Generation

Generate invoices for customer orders.

Supports:

* Flat percentage tax
* Fixed discount
* Percentage discount

Formula:

```text
Subtotal + Tax - Discount = Final Amount
```

---

## Inventory Management

Capabilities:

* Add inventory items
* Update stock quantities
* Retrieve inventory
* AI-assisted stock updates

---

## AI Inventory Recognition

Upload an image and automatically identify inventory items using Gemini Vision.

Example:

```text
coffee_bag.jpg
       ↓
Gemini Vision
       ↓
"Arabica Coffee Beans"
       ↓
Inventory Updated
```

---

# Project Structure

```text
cafe_inventory_backend/
│
├── app/
│   ├── config/
│   ├── dtos/
│   ├── enums/
│   ├── exceptions/
│   ├── extensions/
│   ├── middleware/
│   ├── models/
│   ├── repositories/
│   ├── routes/
│   ├── services/
│   ├── utils/
│   └── ai/
│
├── uploads/
├── logs/
├── migrations/
│
├── docker/
│   ├── flask/
│   ├── nginx/
│   └── postgres/
│
├── tests/
│
├── docker-compose.yml
├── pyproject.toml
├── uv.lock
├── run.py
└── README.md
```

---

# Database Schema

## Orders

```text
orders
├── id
├── customer_name
├── status
├── total_amount
├── created_at
└── updated_at
```

## Order Items

```text
order_items
├── id
├── order_id
├── item_name
├── quantity
└── price
```

## Invoices

```text
invoices
├── id
├── order_id
├── subtotal
├── tax_percentage
├── discount_type
├── discount_value
└── final_amount
```

## Inventory

```text
inventory
├── id
├── item_name
├── quantity
├── created_at
└── updated_at
```

---

# API Endpoints

## Health

```http
GET /health
```

---

## Orders

### Create Order

```http
POST /orders
```

Example Request:

```json
{
  "customer_name": "John",
  "items": [
    {
      "item_name": "Cappuccino",
      "quantity": 2,
      "price": 180
    }
  ]
}
```

### Get All Orders

```http
GET /orders
```

### Update Order Status

```http
PATCH /orders/{id}/status
```

Example:

```json
{
  "status": "preparing"
}
```

---

## Billing

### Generate Invoice

```http
POST /billing/generate/{order_id}
```

Example:

```json
{
  "tax_percentage": 10,
  "discount_type": "fixed",
  "discount_value": 50
}
```

### Get Invoice

```http
GET /billing/{invoice_id}
```

---

## Inventory

### Get Inventory

```http
GET /inventory
```

### Upload Inventory Image

```http
POST /inventory/upload
```

Content-Type:

```text
multipart/form-data
```

Response:

```json
{
  "item_name": "Arabica Coffee Beans",
  "quantity": 1
}
```

---

# Environment Variables

Create a `.env` file:

```env
DB_HOST=postgres
DB_PORT=5432
DB_NAME=cafe_db
DB_USER=postgres
DB_PASSWORD=postgres

GEMINI_API_KEY=your_gemini_api_key

FLASK_ENV=production
```

---

# Running with Docker

## Clone Repository

```bash
git clone <repository-url>
cd cafe_inventory_backend
```

## Configure Environment

```bash
cp .env.example .env
```

Update values if necessary.

## Build Images

```bash
docker compose build --no-cache
```

## Start Services

```bash
docker compose up -d
```

## Verify Containers

```bash
docker ps
```

Expected containers:

```text
nginx
flask1
flask2
postgres
```

## View Logs

```bash
docker compose logs -f
```

Specific service:

```bash
docker compose logs -f flask1
```

## Stop Services

```bash
docker compose down
```

---

# Logging

Application logs:

```text
logs/
├── app.log
└── error.log
```

Logged events:

* Incoming requests
* API responses
* Database errors
* AI recognition events
* Application exceptions

---

# Design Patterns

### DTO Pattern

Separates API contracts from database models.

### Repository Pattern

Encapsulates database access.

### Service Layer Pattern

Contains business logic independent of HTTP and persistence.

### Factory Pattern

Used for Flask application initialization.

---

# Load Balancing

NGINX distributes traffic across multiple Flask instances using round-robin load balancing.

Benefits:

* Scalability
* High availability
* Production-style deployment

---

# Future Improvements

* JWT Authentication
* Redis Caching
* Celery Background Processing
* Kubernetes Deployment
* CI/CD Pipeline
* OpenTelemetry Monitoring

---

# Author

**Advaith Dinesan Pudussery**

Backend Engineer | Full Stack Developer

Built to demonstrate scalable backend architecture, AI integration, containerization, and production-ready engineering practices.
