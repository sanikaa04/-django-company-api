# Company API

A Django REST API for managing companies and their employees.

## Description

This project provides a RESTful API built with Django and Django REST Framework that allows you to manage information about companies and the people who work for them. You can perform CRUD (Create, Read, Update, Delete) operations on both companies and employees, with employees being linked to specific companies.

### Features

- **Company Management**: Create, view, update, and delete company information
- **Employee Management**: Manage employee records with personal and job details
- **Relationships**: Link employees to companies and retrieve employees by company
- **RESTful API**: Standard HTTP methods for all operations
- **Django Admin**: Web interface for database management

## Technologies Used

- **Backend**: Django 5.2, Django REST Framework
- **Database**: SQLite (default, can be changed to PostgreSQL/MySQL)
- **Language**: Python 3.x

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/companyapi.git
   cd companyapi
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django djangorestframework
   ```

4. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (optional, for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://127.0.0.1:8000/`

## API Endpoints

### Companies
- `GET /api/v1/companies/` - List all companies
- `POST /api/v1/companies/` - Create a new company
- `GET /api/v1/companies/{id}/` - Get a specific company
- `PUT /api/v1/companies/{id}/` - Update a company
- `DELETE /api/v1/companies/{id}/` - Delete a company
- `GET /api/v1/companies/{id}/employee/` - Get all employees for a company

### Employees
- `GET /api/v1/employees/` - List all employees
- `POST /api/v1/employees/` - Create a new employee
- `GET /api/v1/employees/{id}/` - Get a specific employee
- `PUT /api/v1/employees/{id}/` - Update an employee
- `DELETE /api/v1/employees/{id}/` - Delete an employee

### Other
- `GET /home/` - Welcome page
- `GET /admin/` - Django admin interface

## Data Models

### Company
- `company_id`: Auto-generated ID
- `name`: Company name (max 100 chars)
- `location`: Company location (max 100 chars)
- `about`: Company description (text)
- `type`: Company type (IT, Finance, Health)
- `added_date`: Auto-generated timestamp
- `active`: Boolean status

### Employee
- `employee_id`: Auto-generated ID
- `first_name`: First name (max 50 chars)
- `last_name`: Last name (max 50 chars)
- `email`: Email address (unique)
- `phone_number`: Phone number (max 15 chars)
- `hire_date`: Date of hire
- `job_title`: Job title (max 100 chars)
- `salary`: Salary (decimal)
- `company`: Foreign key to Company

## Usage Examples

### Create a Company
```bash
curl -X POST http://127.0.0.1:8000/api/v1/companies/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Tech Solutions Inc",
    "location": "New York",
    "about": "Leading technology company",
    "type": "IT"
  }'
```

### Create an Employee
```bash
curl -X POST http://127.0.0.1:8000/api/v1/employees/ \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john.doe@techsolutions.com",
    "phone_number": "+1234567890",
    "hire_date": "2024-01-15",
    "job_title": "Software Developer",
    "salary": 75000.00,
    "company": 1
  }'
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).