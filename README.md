# 💰 Finance Tracking System

A full-stack finance tracking application built with **Django** (backend) and **Next.js** (frontend). This system allows users to manage financial records, track income and expenses, and generate detailed analytics with role-based access control.

---

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Workflow Diagram](#workflow-diagram)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Backend Setup](#backend-setup)
  - [Frontend Setup](#frontend-setup)
- [API Documentation](#api-documentation)
  - [Authentication & Authorization](#authentication--authorization)
  - [Endpoints](#endpoints)
  - [Request/Response Examples](#requestresponse-examples)
- [Database Schema](#database-schema)
- [Role-Based Access Control](#role-based-access-control)
- [Frontend Features](#frontend-features)
- [Development](#development)
- [Testing](#testing)
- [Assumptions & Limitations](#assumptions--limitations)


---

## ✨ Features

### Core Functionality
- ✅ **Financial Record Management**: Create, read, update, and delete financial transactions
- ✅ **Income & Expense Tracking**: Categorize transactions as income or expense
- ✅ **Advanced Filtering**: Filter records by type, category, and date range
- ✅ **Real-time Analytics**: Get summary statistics and detailed breakdowns
- ✅ **User Management**: Create and manage users with different roles

### Analytics & Reporting
- 📊 **Summary Dashboard**: Total income, expenses, current balance, and recent activity
- 📈 **Category Breakdown**: View spending/income by category
- 📅 **Monthly Totals**: Track monthly income, expenses, and balance trends
- 🔍 **Detailed Reports**: Analyst-level insights with granular data

### Security & Access Control
- 🔐 **Role-Based Permissions**: Three-tier access control (Viewer, Analyst, Admin)
- 🛡️ **Header-Based Authentication**: Simple yet effective role verification
- ⚠️ **Input Validation**: Comprehensive validation for all API inputs
- ❌ **Error Handling**: Clear error messages for invalid requests

---

## 🛠️ Tech Stack

### Backend
- **Framework**: Django 6.0.3
- **Language**: Python
- **Database**: SQLite (default, easily swappable)
- **API Style**: RESTful JSON API

### Frontend
- **Framework**: Next.js 14.2.5
- **Library**: React 18.2.0
- **Styling**: Custom CSS (no external libraries)
- **HTTP Client**: Native Fetch API

### Development Tools
- **Package Manager**: npm (frontend), pip (backend)
- **Version Control**: Git

---

## 🏗️ Architecture

This project follows a **client-server architecture** with clear separation of concerns:

```
┌─────────────────────────────────────────────────────┐
│                  Client (Browser)                    │
│                                                      │
│  ┌──────────────────────────────────────────┐       │
│  │      Next.js Frontend (Port 3000)        │       │
│  │  - React Components                      │       │
│  │  - UI Logic & State Management           │       │
│  │  - API Proxy (Rewrites /api/* → 8000)   │       │
│  └──────────────────────────────────────────┘       │
└──────────────────────┬──────────────────────────────┘
                       │ HTTP Requests
                       │ (with X-Role header)
                       ▼
┌─────────────────────────────────────────────────────┐
│              Server (Django Backend)                 │
│                                                      │
│  ┌──────────────────────────────────────────┐       │
│  │     Django Application (Port 8000)       │       │
│  │  - URL Routing (finance/urls.py)         │       │
│  │  - Views & Business Logic (views.py)     │       │
│  │  - Role-Based Authorization              │       │
│  │  - Input Validation                      │       │
│  └──────────────────────────────────────────┘       │
│                       │                              │
│  ┌──────────────────────────────────────────┐       │
│  │       Data Models (models.py)            │       │
│  │  - FinanceUser                           │       │
│  │  - FinancialRecord                       │       │
│  └──────────────────────────────────────────┘       │
│                       │                              │
│  ┌──────────────────────────────────────────┐       │
│  │        SQLite Database                   │       │
│  │  - Persistent Storage                    │       │
│  │  - Relational Data                       │       │
│  └──────────────────────────────────────────┘       │
└─────────────────────────────────────────────────────┘
```

### Key Architectural Decisions

1. **Proxy Pattern**: Next.js rewrites `/api/*` requests to Django backend, avoiding CORS issues
2. **Stateless API**: Role passed via `X-Role` header (no session management)
3. **Single App Design**: All finance logic in one Django app for simplicity
4. **RESTful Design**: Standard HTTP methods (GET, POST, PUT, DELETE)

---

## 📁 Project Structure

```
Intern/
│
├── financesys/                          # Django Backend
│   ├── financesys/                      # Project Configuration
│   │   ├── __init__.py
│   │   ├── settings.py                  # Django settings (DB, middleware, apps)
│   │   ├── urls.py                      # Root URL configuration
│   │   ├── asgi.py                      # ASGI config
│   │   └── wsgi.py                      # WSGI config
│   │
│   ├── finance/                         # Main Application
│   │   ├── migrations/                  # Database migrations
│   │   │   ├── 0001_initial.py         # Initial schema
│   │   │   └── 0002_financialrecord_user.py  # Add user relationship
│   │   ├── __init__.py
│   │   ├── models.py                    # Data models (FinanceUser, FinancialRecord)
│   │   ├── views.py                     # API endpoints & business logic
│   │   ├── urls.py                      # App-level URL routing
│   │   ├── admin.py                     # Django admin config
│   │   ├── apps.py                      # App configuration
│   │   └── tests.py                     # Test suite
│   │
│   ├── db.sqlite3                       # SQLite database (gitignored)
│   ├── manage.py                        # Django management script
│   ├── requirements.txt                 # Python dependencies
│   └── README.md                        # Backend documentation
│
├── finance-frontend/                    # Next.js Frontend
│   ├── app/                             # Next.js App Router
│   │   ├── globals.css                  # Global styles
│   │   ├── layout.js                    # Root layout component
│   │   └── page.js                      # Main application page
│   │
│   ├── public/                          # Static assets
│   ├── .gitignore
│   ├── next.config.mjs                  # Next.js config (API rewrites)
│   ├── jsconfig.json                    # JavaScript config
│   ├── package.json                     # Node dependencies
│   ├── package-lock.json                # Dependency lock file
│   └── README.md                        # Frontend documentation
│
└── .gitignore                           # Root gitignore
```

---

## 🔄 Workflow Diagram

### User Interaction Flow

```mermaid
graph TB
    Start[User Opens Browser] --> Frontend[Next.js Frontend<br/>localhost:3000]
    Frontend --> SelectRole[Select Role from Dropdown<br/>viewer/analyst/admin]
    SelectRole --> Action{Choose Action}
    
    Action -->|View Data| ViewActions[Get Summary / Records / Users]
    Action -->|Create Data| CreateActions[Create User / Record]
    Action -->|Update Data| UpdateActions[Update Record]
    Action -->|Delete Data| DeleteActions[Delete Record]
    
    ViewActions --> SendRequest[Send HTTP Request<br/>with X-Role Header]
    CreateActions --> SendRequest
    UpdateActions --> SendRequest
    DeleteActions --> SendRequest
    
    SendRequest --> Proxy[Next.js API Proxy<br/>Rewrites to localhost:8000]
    Proxy --> Django[Django Backend<br/>Port 8000]
    
    Django --> CheckRole{Validate X-Role Header}
    CheckRole -->|Missing/Invalid| Error400[Return 400 Error]
    CheckRole -->|Insufficient Permissions| Error403[Return 403 Error]
    CheckRole -->|Valid| ProcessRequest[Process Request]
    
    ProcessRequest --> ValidateInput{Validate Input Data}
    ValidateInput -->|Invalid| Error400_Bad[Return 400 Error]
    ValidateInput -->|Valid| ExecuteOperation[Execute Database Operation]
    
    ExecuteOperation --> QueryDB[(SQLite Database)]
    QueryDB --> ReturnData[Return JSON Response]
    
    ReturnData --> Frontend
    Frontend --> DisplayResult[Display Result in UI]
    DisplayResult --> Action
    
    Error400 --> Frontend
    Error403 --> Frontend
    Error400_Bad --> Frontend
```

### Role-Based Permission Flow

```mermaid
graph LR
    Request[API Request] --> CheckHeader{X-Role Header Present?}
    
    CheckHeader -->|No| Error1[400: Header Required]
    CheckHeader -->|Yes| ValidateRole{Valid Role?}
    
    ValidateRole -->|No| Error2[400: Invalid Role]
    ValidateRole -->|Yes| CheckPermission{Has Permission?}
    
    CheckPermission -->|No| Error3[403: Permission Denied]
    CheckPermission -->|Yes| Process[Process Request]
    
    Process --> Success[200/201: Success]
    
    Error1 --> End[End]
    Error2 --> End
    Error3 --> End
    Success --> End
```

### Data Flow for Creating a Record

```mermaid
sequenceDiagram
    participant U as User
    participant F as Frontend (Next.js)
    participant P as API Proxy
    participant D as Django Backend
    participant V as Validation Layer
    participant DB as SQLite Database
    
    U->>F: Fill record form & submit
    F->>F: Build JSON body
    F->>P: POST /api/records<br/>(with X-Role: admin)
    P->>D: Forward to http://localhost:8000/api/records/
    D->>V: Validate X-Role header
    V->>D: Role is valid (admin)
    D->>V: Parse & validate request body
    V->>D: All fields valid
    D->>DB: INSERT INTO financial_record
    DB->>D: Record created (id=1)
    D->>P: 201 Created + JSON response
    P->>F: Return response
    F->>U: Display success message & record details
```

---

## 🚀 Getting Started

### Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** ([Download](https://www.python.org/downloads/))
- **Node.js 18+** ([Download](https://nodejs.org/))
- **npm** (comes with Node.js)
- **Git** ([Download](https://git-scm.com/))

### Backend Setup

1. **Navigate to the backend directory:**
   ```bash
   cd financesys
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

   The backend will be available at: `http://127.0.0.1:8000/api/`

### Frontend Setup

1. **Open a new terminal and navigate to the frontend directory:**
   ```bash
   cd finance-frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm run dev
   ```

   The frontend will be available at: `http://localhost:3000`

### Verify Installation

1. Ensure both servers are running:
   - Backend: `http://127.0.0.1:8000/api/`
   - Frontend: `http://localhost:3000`

2. Visit the frontend URL in your browser

3. Use the "Check API" button to verify connectivity

---

## 📚 API Documentation

Base URL: `http://127.0.0.1:8000/api/`

All responses are in JSON format.

### Authentication & Authorization

This API uses a **header-based role system** instead of traditional authentication.

#### Required Header

Every protected endpoint requires the `X-Role` header:

```
X-Role: viewer    # Read-only access (limited)
X-Role: analyst   # Read access with filtering & analytics
X-Role: admin     # Full access (read, write, delete)
```

#### Error Responses

| Status Code | Response | Description |
|-------------|----------|-------------|
| 400 | `{"error": "X-Role header is required"}` | Missing header |
| 400 | `{"error": "Invalid role"}` | Invalid role value |
| 403 | `{"error": "Permission denied"}` | Insufficient permissions |

### Endpoints

#### 1. Health Check

**GET** `/api/`

Check if the backend is running.

**Response:**
```json
{
  "message": "Finance backend running"
}
```

---

#### 2. User Management

**GET** `/api/users/`

Retrieve all users.

**Required Role:** `admin`

**Response:**
```json
[
  {
    "id": 1,
    "name": "Rahul",
    "role": "viewer"
  },
  {
    "id": 2,
    "name": "Admin User",
    "role": "admin"
  }
]
```

---

**POST** `/api/users/`

Create a new user.

**Required Role:** `admin`

**Request Body:**
```json
{
  "name": "John Doe",
  "role": "analyst"
}
```

**Validation Rules:**
- `name`: Required, non-empty string
- `role`: Must be one of: `viewer`, `analyst`, `admin`

**Success Response (201):**
```json
{
  "id": 3,
  "name": "John Doe",
  "role": "analyst"
}
```

**Error Response (400):**
```json
{
  "errors": {
    "name": "is required",
    "role": "must be viewer, analyst, or admin"
  }
}
```

---

#### 3. Financial Records

**GET** `/api/records/`

Retrieve financial records with optional filtering.

**Required Role:** `viewer`, `analyst`, or `admin`

**Query Parameters:**
| Parameter | Type | Description | Allowed Roles |
|-----------|------|-------------|---------------|
| `type` | string | Filter by `income` or `expense` | analyst, admin |
| `category` | string | Case-insensitive partial match | analyst, admin |
| `start_date` | date | Filter from date (YYYY-MM-DD) | analyst, admin |
| `end_date` | date | Filter to date (YYYY-MM-DD) | analyst, admin |

**Note:** Viewers can only retrieve unfiltered records.

**Example Requests:**
```
GET /api/records/                          # All records
GET /api/records/?type=income              # Only income
GET /api/records/?category=food            # Category contains "food"
GET /api/records/?start_date=2026-04-01&end_date=2026-04-30
```

**Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "user_name": "Rahul",
    "amount": 2500.00,
    "type": "income",
    "category": "Salary",
    "date": "2026-04-02",
    "notes": "Monthly salary"
  },
  {
    "id": 2,
    "user_id": 1,
    "user_name": "Rahul",
    "amount": 150.50,
    "type": "expense",
    "category": "Food",
    "date": "2026-04-03",
    "notes": "Grocery shopping"
  }
]
```

---

**POST** `/api/records/`

Create a new financial record.

**Required Role:** `admin`

**Request Body:**
```json
{
  "user_id": 1,
  "amount": 2500.00,
  "type": "income",
  "category": "Salary",
  "date": "2026-04-02",
  "notes": "Monthly salary"
}
```

**Validation Rules:**
- `user_id`: Required, must be a positive integer, user must exist
- `amount`: Required, must be a number greater than 0
- `type`: Required, must be `income` or `expense`
- `category`: Required, non-empty string
- `date`: Required, must be in YYYY-MM-DD format
- `notes`: Optional, defaults to empty string

**Success Response (201):**
```json
{
  "id": 3,
  "user_id": 1,
  "user_name": "Rahul",
  "amount": 2500.00,
  "type": "income",
  "category": "Salary",
  "date": "2026-04-02",
  "notes": "Monthly salary"
}
```

---

**PUT** `/api/records/<id>/`

Update an existing record (partial updates supported).

**Required Role:** `admin`

**Request Body (all fields optional):**
```json
{
  "amount": 3000.00,
  "notes": "Updated salary amount"
}
```

**Success Response (200):**
```json
{
  "id": 1,
  "user_id": 1,
  "user_name": "Rahul",
  "amount": 3000.00,
  "type": "income",
  "category": "Salary",
  "date": "2026-04-02",
  "notes": "Updated salary amount"
}
```

**Error Response (404):**
```json
{
  "error": "Record not found"
}
```

---

**DELETE** `/api/records/<id>/`

Delete a financial record.

**Required Role:** `admin`

**Success Response (200):**
```json
{
  "message": "Record deleted"
}
```

---

#### 4. Summary & Analytics

**GET** `/api/summary/`

Get basic financial summary.

**Required Role:** `viewer`, `analyst`, or `admin`

**Response:**
```json
{
  "total_income": 5000.00,
  "total_expenses": 1500.50,
  "current_balance": 3499.50,
  "recent_activity": [
    {
      "id": 5,
      "user_id": 1,
      "user_name": "Rahul",
      "amount": 200.00,
      "type": "expense",
      "category": "Entertainment",
      "date": "2026-04-05",
      "notes": "Movie tickets"
    }
  ]
}
```

---

**GET** `/api/summary/details/`

Get detailed analytics with category breakdown and monthly totals.

**Required Role:** `analyst` or `admin`

**Response:**
```json
{
  "category_breakdown": [
    {
      "category": "Food",
      "type": "expense",
      "total": 450.50
    },
    {
      "category": "Salary",
      "type": "income",
      "total": 5000.00
    },
    {
      "category": "Transport",
      "type": "expense",
      "total": 200.00
    }
  ],
  "monthly_totals": [
    {
      "month": "2026-04",
      "income": 5000.00,
      "expense": 1500.50,
      "balance": 3499.50
    },
    {
      "month": "2026-03",
      "income": 4800.00,
      "expense": 1200.00,
      "balance": 3600.00
    }
  ]
}
```

---

### Request/Response Examples

#### Example 1: Create a User (Admin)

```bash
curl -X POST http://127.0.0.1:8000/api/users/ \
  -H "X-Role: admin" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Smith",
    "role": "analyst"
  }'
```

#### Example 2: Create a Record (Admin)

```bash
curl -X POST http://127.0.0.1:8000/api/records/ \
  -H "X-Role: admin" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "amount": 150.75,
    "type": "expense",
    "category": "Groceries",
    "date": "2026-04-06",
    "notes": "Weekly groceries"
  }'
```

#### Example 3: Get Filtered Records (Analyst)

```bash
curl -X GET "http://127.0.0.1:8000/api/records/?type=expense&start_date=2026-04-01&end_date=2026-04-30" \
  -H "X-Role: analyst"
```

#### Example 4: Get Summary (Viewer)

```bash
curl -X GET http://127.0.0.1:8000/api/summary/ \
  -H "X-Role: viewer"
```

---

## 🗄️ Database Schema

### Entity Relationship Diagram

```mermaid
erDiagram
    FINANCEUSER ||--o{ FINANCIALRECORD : has
    FINANCEUSER {
        int id PK
        string name
        string role
    }
    FINANCIALRECORD {
        int id PK
        int user_id FK
        decimal amount
        string entry_type
        string category
        date date
        text notes
    }
```

### Tables

#### FinanceUser

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | Integer | Primary Key, Auto-increment | Unique user identifier |
| `name` | String (100) | Not null | User's name |
| `role` | String (20) | Not null, choices: viewer/analyst/admin | User's role |

#### FinancialRecord

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | Integer | Primary Key, Auto-increment | Unique record identifier |
| `user_id` | Integer | Foreign Key → FinanceUser.id, nullable | Owner of the record |
| `amount` | Decimal (12,2) | Not null, > 0 | Transaction amount |
| `entry_type` | String (20) | Not null, choices: income/expense | Type of transaction |
| `category` | String (100) | Not null | Category (e.g., Food, Salary) |
| `date` | Date | Not null | Transaction date |
| `notes` | Text | Nullable, default: "" | Additional notes |

---

## 🔐 Role-Based Access Control

### Permission Matrix

| Endpoint | Viewer | Analyst | Admin |
|----------|--------|---------|-------|
| `GET /api/` | ✅ | ✅ | ✅ |
| `GET /api/users/` | ❌ | ❌ | ✅ |
| `POST /api/users/` | ❌ | ❌ | ✅ |
| `GET /api/records/` (unfiltered) | ✅ | ✅ | ✅ |
| `GET /api/records/` (filtered) | ❌ | ✅ | ✅ |
| `POST /api/records/` | ❌ | ❌ | ✅ |
| `PUT /api/records/<id>/` | ❌ | ❌ | ✅ |
| `DELETE /api/records/<id>/` | ❌ | ❌ | ✅ |
| `GET /api/summary/` | ✅ | ✅ | ✅ |
| `GET /api/summary/details/` | ❌ | ✅ | ✅ |

### Role Descriptions

#### 👁️ Viewer
- **Purpose**: Read-only access for basic monitoring
- **Capabilities**:
  - View all records (no filtering)
  - View basic summary (totals & recent activity)
- **Limitations**:
  - Cannot filter records
  - Cannot view detailed analytics
  - Cannot create/update/delete anything

#### 📊 Analyst
- **Purpose**: Data analysis and reporting
- **Capabilities**:
  - All viewer permissions
  - Filter records by type, category, date range
  - View detailed analytics (category breakdown, monthly totals)
- **Limitations**:
  - Cannot create/update/delete records or users

#### 👑 Admin
- **Purpose**: Full system management
- **Capabilities**:
  - All analyst permissions
  - Create users
  - Create financial records
  - Update financial records
  - Delete financial records
- **Responsibilities**:
  - Manage user accounts
  - Maintain data integrity

---

## 🎨 Frontend Features

### User Interface Components

1. **Role Selector**
   - Dropdown to select X-Role header
   - Applies to all subsequent API calls
   - Options: viewer, analyst, admin

2. **Quick Actions**
   - Check API status
   - Get summary
   - Get summary details

3. **User Management Section**
   - View all users
   - Create new users with name and role

4. **Records Management Section**
   - **Filtering**: Type, category, date range
   - **View Records**: With or without filters
   - **Create Record**: Form with all required fields
   - **Update Record**: Partial update support
   - **Delete Record**: By record ID

5. **Response Display**
   - Real-time JSON output
   - Syntax-highlighted formatting
   - Status indicator (Success/Error/Loading)

### Design Principles

- **Clean Layout**: Card-based sections with clear hierarchy
- **Responsive Grid**: Adapts to different screen sizes
- **Visual Feedback**: Loading states, disabled buttons, status messages
- **Dark Output Panel**: High-contrast JSON display

---

## 💻 Development

### Running in Development Mode

Both servers support hot-reloading:

**Backend (Django):**
- Auto-reloads on code changes
- Detailed error pages with stack traces
- SQL query logging in console

**Frontend (Next.js):**
- Fast Refresh for instant updates
- Component-level error boundaries
- Build warnings in console

### Code Organization

#### Backend Best Practices
- **Views**: Single responsibility per function
- **Validation**: Centralized validation functions
- **Serialization**: Consistent `to_dict()` helpers
- **Error Handling**: Uniform error response format

#### Frontend Best Practices
- **State Management**: React hooks (`useState`)
- **API Calls**: Centralized `callApi()` function
- **Form Handling**: Controlled components
- **Error Handling**: Try-catch with user feedback

### Adding New Features

#### Backend
1. Define model in `models.py` (if needed)
2. Create migration: `python manage.py makemigrations`
3. Add view function in `views.py`
4. Register URL in `finance/urls.py`
5. Implement validation and error handling

#### Frontend
1. Add state variables in `page.js`
2. Create form/input components
3. Add button with `callApi()` handler
4. Update UI to display new data

---

## 🧪 Testing

### Manual Testing Checklist

1. **Health Check**
   - [ ] Backend responds to `GET /api/`
   - [ ] Frontend displays "Ready" status

2. **User Management**
   - [ ] Create user with admin role
   - [ ] Retrieve user list
   - [ ] Validate role restrictions (non-admin cannot access)

3. **Record CRUD**
   - [ ] Create income record
   - [ ] Create expense record
   - [ ] Retrieve all records
   - [ ] Filter by type
   - [ ] Filter by category
   - [ ] Filter by date range
   - [ ] Update record (partial)
   - [ ] Delete record

4. **Analytics**
   - [ ] Get basic summary
   - [ ] Get detailed analytics
   - [ ] Verify calculations (income - expense = balance)

5. **Role-Based Access**
   - [ ] Viewer cannot filter records
   - [ ] Viewer cannot see detailed analytics
   - [ ] Analyst cannot create/update/delete
   - [ ] Admin has full access
   - [ ] Missing X-Role returns 400
   - [ ] Invalid role returns 400

### API Testing with cURL

See [Request/Response Examples](#requestresponse-examples) section for ready-to-use cURL commands.

### Browser Testing

1. Open frontend at `http://localhost:3000`
2. Test all UI interactions
3. Verify JSON responses in "Last Response" panel
4. Check browser console for errors

---

## ⚠️ Assumptions & Limitations

### Current Assumptions

1. **Simple Authentication**: No password-based auth; roles controlled by header only
2. **Single Database**: SQLite for development (not production-ready)
3. **Trusted Clients**: X-Role header can be spoofed (not secure for production)
4. **No Pagination**: All records returned in single request
5. **No Rate Limiting**: No request throttling implemented
6. **Basic Validation**: Server-side only, no client-side validation
7. **UTC Timezone**: All dates stored in UTC
8. **No Soft Deletes**: Deleted records are permanently removed

### Known Limitations

1. **Security**: Header-based auth is not suitable for production
2. **Scalability**: SQLite may not handle high concurrency
3. **Performance**: No caching or query optimization
4. **Audit Trail**: No logging of who made changes
5. **Data Integrity**: No cascade rules for user deletion
6. **Internationalization**: English-only interface
7. **Accessibility**: Basic ARIA support only
8. **Mobile Responsiveness**: Limited mobile optimization

---

