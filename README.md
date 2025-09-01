# Performance Management API

A comprehensive Flask-based REST API for managing employee performance reviews, goals, and analytics in an organization.

## Features

- **Authentication System**: Mock authentication with login/logout endpoints
- **Review Management**: Create, submit, and retrieve performance reviews
- **Performance Analytics**: Track employee performance trends and identify outliers
- **Goal Management**: Manage and track employee goals
- **Department Analytics**: Generate department-level performance summaries
- **Advanced Analytics**: Performance trend analysis and outlier detection algorithms

## Technology Stack

- **Backend**: Flask (Python web framework)
- **Database**: MySQL with SQLAlchemy ORM
- **Environment Management**: python-dotenv
- **Database Connector**: mysql-connector-python

## Project Structure

```
performance_management/
├── app/
│   ├── __init__.py          # Application factory and route registration
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection and session management
│   ├── models.py            # SQLAlchemy database models
│   ├── routes.py            # API endpoints and route handlers
│   └── services.py          # Business logic and service functions
├── algorithm.py             # Performance analysis algorithms
├── requirements.txt         # Python dependencies
├── run.py                   # Application entry point
├── schema.sql              # Database schema
└── README.md               # Project documentation
```

## Database Schema

The application uses the following main entities:

- **Employee**: Store employee information
- **ReviewCycle**: Manage review periods
- **Review**: Performance review records
- **Score**: Individual scores for review criteria
- **Goal**: Employee goals and objectives
- **User**: User authentication data
- **ScoreAuditLog**: Track score changes

## Installation

### Prerequisites

- Python 3.8+
- MySQL Server
- Virtual environment (recommended)

### Setup Steps

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd performance_management
   ```

2. **Create and activate virtual environment**

   ```bash
   python -m venv .venv
   # On Windows
   .venv\Scripts\activate
   # On Linux/Mac
   source .venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration**
   Create a `.env` file in the root directory:

   ```
   DB_USER=your_mysql_username
   DB_PASSWORD=your_mysql_password
   DB_HOST=localhost
   DB_NAME=performance_management
   ```

5. **Database Setup**

   ```bash
   # Initialize database tables
   flask init-db
   ```

6. **Run the application**
   ```bash
   python run.py
   ```

The API will be available at `http://localhost:5000`

## Testing & Verification

To ensure your Performance Management API is working correctly, several testing options are available:

### Quick Test (No additional dependencies)

```bash
python quick_test.py
```

This runs basic tests using Python's standard library to verify:

- Server is running
- Basic endpoints are responding
- Authentication is working
- Error handling is correct

### Manual Testing Guide

```bash
python manual_testing_guide.py
```

This displays detailed curl commands and step-by-step testing instructions for manual verification.

### Comprehensive Automated Testing

First install the requests library:

```bash
pip install requests
```

Then run the comprehensive test suite:

```bash
python test_api.py
```

### Testing Checklist

✅ **Server Health**

- Server starts without errors
- Root endpoint returns API information
- Health endpoint returns status

✅ **Authentication**

- Login works with correct credentials (admin/password)
- Login fails with wrong credentials
- Logout works properly

✅ **API Endpoints**

- Review creation accepts valid data
- Review creation rejects invalid data
- Employee endpoints return appropriate responses
- Department endpoints work correctly
- Error handling returns proper HTTP status codes

✅ **Database**

- Database initialization works (`flask init-db`)
- Tables are created properly

### Common Issues & Solutions

**❌ Connection refused / Server not accessible:**

- Make sure server is running: `python run.py`
- Check if port 5000 is available

**❌ Database connection errors:**

- Check `.env` file configuration
- Ensure MySQL server is running
- Verify database credentials

**❌ Import errors:**

- Install requirements: `pip install -r requirements.txt`
- Activate virtual environment

**❌ 500 Internal Server Error:**

- Check server logs for detailed error
- Database might not be initialized: `flask init-db`

## API Endpoints

### General

- `GET /` - API information and available endpoints
- `GET /health` - Health check endpoint

### Authentication

- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout

### Review Management

- `POST /api/reviews` - Create a new review
- `PUT /api/reviews/<id>/submit` - Submit a review
- `GET /api/reviews/<id>` - Get review details
- `GET /api/employees/<id>/reviews` - Get employee review history

### Performance Analytics

- `GET /api/employees/<id>/performance-trend` - Get performance trend data
- `GET /api/employees/<id>/goals` - Get employee goals
- `GET /api/departments/<name>/summary` - Get department performance summary

## API Usage Examples

### Authentication

```bash
# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "password"}'
```

### Create Review

```bash
curl -X POST http://localhost:5000/api/reviews \
  -H "Content-Type: application/json" \
  -d '{
    "employee_id": 1,
    "reviewer_id": 2,
    "cycle_id": 1,
    "review_type": "manager",
    "scores": [
      {"criteria": "technical", "score": 8, "comments": "Good technical skills"},
      {"criteria": "communication", "score": 7, "comments": "Needs improvement"}
    ]
  }'
```

### Get Performance Trend

```bash
curl http://localhost:5000/api/employees/1/performance-trend
```

## Performance Analysis Algorithm

The application includes sophisticated performance analysis algorithms that:

1. **Identify High Performers**: Employees consistently performing above department average
2. **Detect At-Risk Employees**: Employees with performance decline >15% over quarters
3. **Find Underperformers**: Employees significantly below department mean (>1 standard deviation)
4. **Track Goal Achievement Issues**: Employees with consistently low goal completion rates (<60%)

### Algorithm Usage

```python
from algorithm import analyze_performance_data

# Sample data structure
data = {
    "employees": [...],
    "department_averages": {...}
}

result = analyze_performance_data(data)
```

## Configuration

### Database Configuration

The application uses environment variables for database configuration:

- `DB_USER`: MySQL username
- `DB_PASSWORD`: MySQL password
- `DB_HOST`: MySQL host (default: localhost)
- `DB_NAME`: Database name

### Review Scoring Weights

Performance scores are calculated using weighted averages:

- Manager Review: 50%
- Self Review: 30%
- Peer Review: 20%

## Development

### Running in Development Mode

The application runs in debug mode by default when using `python run.py`.

### Database Migrations

Use Flask CLI commands for database operations:

```bash
flask init-db  # Initialize database tables
```

### Adding New Features

1. Define new models in `app/models.py`
2. Add business logic in `app/services.py`
3. Create API endpoints in `app/routes.py`
4. Update database schema as needed

## Error Handling

The API returns appropriate HTTP status codes:

- `200`: Success
- `201`: Created
- `400`: Bad Request (missing required fields)
- `401`: Unauthorized
- `404`: Not Found
- `500`: Internal Server Error

## Security Considerations

- Currently implements mock authentication for demonstration
- In production, implement proper JWT token authentication
- Add input validation and sanitization
- Implement rate limiting
- Use HTTPS in production

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is for educational/demonstration purposes.

## Support

For questions or issues, please refer to the project documentation or create an issue in the repository.
