# FastAPI CRUD API for Products

This project provides a simple CRUD (Create, Read, Update, Delete) API for managing products using FastAPI.

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd fastapi-crud-api
   ```
2. Create a virtual environment and activate it (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate # On Windows: .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

1. Run the FastAPI application using uvicorn:
   ```bash
   uvicorn main:app --reload
   ```
   The API will be available at `http://127.0.0.1:8000`.

2. You can access the interactive API documentation (Swagger UI) at `http://127.0.0.1:8000/docs`.

## API Endpoints

### Products

- `POST /products/`:
  - **Description**: Creates a new product.
  - **Request Body**: `Product` object (without `id`)
  - **Response**: `Product` object with assigned `id`

- `GET /products/`:
  - **Description**: Returns a list of all products.
  - **Response**: `List[Product]`

- `GET /products/{product_id}`:
  - **Description**: Returns a single product by its ID.
  - **Response**: `Product` object

- `PUT /products/{product_id}`:
  - **Description**: Updates an existing product by its ID.
  - **Request Body**: `Product` object (with desired updates)
  - **Response**: Updated `Product` object

- `DELETE /products/{product_id}`:
  - **Description**: Deletes a product by its ID.
  - **Response**: `{"message": "Product deleted successfully"}`

## Example Usage (using `curl`)

### Create a Product
```bash
curl -X POST "http://127.0.0.1:8000/products/" \
     -H "Content-Type: application/json" \
     -d '{"name": "Laptop", "description": "Powerful portable computer", "price": 1200.0}'
```

### Get All Products
```bash
curl -X GET "http://127.0.0.1:8000/products/"
```

### Get a Single Product
```bash
curl -X GET "http://127.0.0.1:8000/products/1"
```

### Update a Product
```bash
curl -X PUT "http://127.0.0.1:8000/products/1" \
     -H "Content-Type: application/json" \
     -d '{"name": "Gaming Laptop", "description": "High-performance gaming machine", "price": 1500.0}'
```

### Delete a Product
```bash
curl -X DELETE "http://127.0.0.1:8000/products/1"
```
