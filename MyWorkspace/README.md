# This is Employee Management REST API Named as MANAGE-API

## Project Overview
This project is a backend RESTful API built using **Django** and **Django Rest Framework (DRF)**.
It provides secure CRUD operations for managing employees and is protected using **JWT authentication**.

The API is designed to be consumed by any frontend or client application.  
No frontend/UI is included as this is a backend-only service.

---

## Tech Stack
- Python
- Django
- Django Rest Framework
- JWT Authentication (SimpleJWT)
- SQLite (default database)
- Postman (for API testing)

---

##  Setup Instructions

1. Clone the repository
2. Create and activate virtual environment
3. Install dependencies
4. Apply database migrations
5. Create superuser ("username":"dishanttanwar" , "password":"test@123456" )
6. Run the development server

### Authentication (JWT)
POST /api/token/ to obtain access and refresh tokens. Use access token as Bearer Token for all
protected APIs.

### API Endpoints
POST /api/employees/ – Create employee
GET /api/employees/ – List employees
GET /api/employees/{id}/ – Retrieve employee
PUT /api/employees/{id}/ – Update employee
DELETE /api/employees/{id}/ – Delete employee

### Filtering & Pagination
Filter by department or role using query parameters. Pagination supported with max 10 records per
page.

### Testing
Run python manage.py test to execute automated tests.

Author
Dishant Tanwar