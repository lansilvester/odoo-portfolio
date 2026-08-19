# Lokon Education - Odoo 17 Custom Module

> Portfolio Project — Yayasan Pendidikan Lokon  
> Developer: [Nama Anda] | Interview Date: 2026

## Overview

Custom Odoo 17 module untuk manajemen program pendidikan Yayasan Pendidikan Lokon. Module ini mendemonstrasikan kemampuan:

- **Odoo ORM** — Custom models, computed fields, constraints, workflow states
- **XML/QWeb** — Backend form/tree views + Website frontend templates
- **PostgreSQL** — SQL view untuk reporting analytics
- **REST API** — JSON endpoints untuk integrasi eksternal
- **Webhook** — Callback endpoints untuk integrasi payment gateway / SMS / third-party
- **Security** — Access control rules per model

## Tech Stack

| Component | Technology |
|---|---|
| ERP Platform | Odoo 17 (Community) |
| Language | Python 3 |
| Database | PostgreSQL 15 |
| Template Engine | QWeb (XML) |
| Container | Docker + Docker Compose |
| OS | macOS (development) |

## Module Structure

```
lokon_education/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── education_program.py          # Model utama Program Pendidikan
│   ├── education_enrollment.py       # Model Pendaftaran Siswa
│   └── education_program_report.py   # SQL View untuk reporting
├── controllers/
│   ├── __init__.py
│   └── main.py                       # Website routes + REST API + Webhook
├── views/
│   ├── education_program_views.xml       # Backend views (form, tree, search)
│   ├── education_program_website_views.xml  # QWeb website templates
│   ├── education_enrollment_views.xml    # Enrollment backend views
│   └── education_program_report_views.xml  # Report tree view
├── security/
│   └── ir.model.access.csv           # Access control rules
├── data/
│   └── sample_programs.xml           # Sample data (4 programs)
└── static/
    └── description/
        └── icon.svg                  # Module icon
```

## Database Schema (ERD)

```
┌─────────────────────────────┐       ┌─────────────────────────────┐
│     education_program       │       │     education_enrollment     │
├─────────────────────────────┤       ├─────────────────────────────┤
│ id          INTEGER (PK)    │       │ id          INTEGER (PK)    │
│ name        VARCHAR         │◄──┐   │ name        VARCHAR         │
│ code        VARCHAR (UNIQUE)│   │   │ student_name VARCHAR        │
│ description TEXT            │   │   │ student_nisn VARCHAR        │
│ level       ENUM            │   │   │ student_birth_date DATE     │
│ category    ENUM            │   │   │ student_gender ENUM         │
│ price       FLOAT           │   │   │ student_address TEXT        │
│ monthly_fee FLOAT           │   │   │ parent_name VARCHAR         │
│ capacity    INTEGER         │   │   │ parent_phone VARCHAR        │
│ enrolled_count INT (computed)│   │   │ parent_email VARCHAR        │
│ available_slots INT (comp.) │   │   │ parent_address TEXT         │
│ state       ENUM            │   ├───│ program_id    INTEGER (FK)  │
│ website_published BOOLEAN  │   │   │ enrollment_date DATE        │
│ date_start   DATE           │   │   │ state         ENUM          │
│ date_end     DATE           │   │   │ payment_method ENUM         │
│ responsible_id INT (FK→res.users)│  │ company_id    INT (FK→res.company)│
│ image_1920   IMAGE          │   │   │ notes         TEXT          │
│ product_id   INT (FK→product)│   │   └─────────────────────────────┘
│ created_at   DATETIME       │   │
│ updated_at   DATETIME       │   │
└─────────────────────────────┘   │
                                  │
┌─────────────────────────────┐   │
│ education_program_tag       │   │
├─────────────────────────────┤   │
│ id          INTEGER (PK)    │   │
│ name        VARCHAR         │   │
│ color       INTEGER         │   │
└─────────────────────────────┘   │
                                  │
Many2many: education_program       │
    tag_ids ──────────────────────┘
    teacher_ids → res.users
```

## API Endpoints

### REST API (JSON)

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/programs` | List semua program aktif |
| GET | `/api/programs/<id>` | Detail program tertentu |
| POST | `/api/programs/enroll` | Buat pendaftaran baru |

**Request Example — Create Enrollment:**
```json
POST /api/programs/enroll
Content-Type: application/json

{
  "program_id": 1,
  "student_name": "Budi Santoso",
  "student_nisn": "0012345678",
  "student_gender": "male",
  "parent_name": "Ahmad Santoso",
  "parent_phone": "081234567890",
  "parent_email": "ahmad@email.com"
}
```

**Response:**
```json
{
  "status": "ok",
  "enrollment_id": 2,
  "enrollment_name": "YPLOKON/0002",
  "message": "Enrollment created successfully"
}
```

### Webhook Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/webhook/enrollment/status` | Update status enrollment dari external system |
| GET/POST | `/webhook/enrollment/callback` | Terima callback dari SMS/email gateway |

**Webhook Status Update:**
```json
POST /webhook/enrollment/status
Content-Type: application/json

{
  "token": "lokon-webhook-secret-2024",
  "enrollment_id": 1,
  "status": "paid"
}
```

**Valid States:** draft → confirmed → paid → active | cancelled

### Website Routes

| Route | Description |
|---|---|
| `/programs` | Halaman daftar program (public) |
| `/program/<id>` | Detail program |
| `/program/<id>/enroll` | Form pendaftaran online |

## Setup (Development)

### Prerequisites
- Docker & Docker Compose installed
- ~2GB disk space for images

### Quick Start
```bash
# Clone / navigate to project
cd ~/odoo-portfolio

# Start containers
docker compose up -d

# Create database with demo data
docker compose exec odoo odoo -d lokon_portfolio \
  -r odoo -w odoo \
  --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons \
  -i base --stop-after-init --without-demo=False

# Install custom module
docker compose exec odoo odoo -d lokon_portfolio \
  -r odoo -w odoo \
  --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons \
  -i lokon_education,website,website_sale --stop-after-init

# Restart
docker compose restart odoo
```

### Access
| Service | URL |
|---|---|
| Backend | http://localhost:8069/web/login |
| Website | http://localhost:8069 |
| Programs | http://localhost:8069/programs |
| API | http://localhost:8069/api/programs |

**Login:** admin / admin

## Features Demonstrated

### 1. Odoo ORM & Models
- `_name`, `_description`, `_order`, `_inherit` (mail.thread)
- `fields.Selection`, `fields.Many2one`, `fields.One2many`, `fields.Many2many`
- `fields.Image`, `fields.Float`, `fields.Integer`, `fields.Boolean`
- `@api.depends` computed fields
- `@api.constrains` validation
- `_sql_constraints` database-level constraints
- Workflow states (draft → active → closed)

### 2. XML/QWeb Views
- Backend: tree, form, search views with decorations
- Frontend: QWeb templates with `t-foreach`, `t-if`, `t-esc`
- Website integration with `website.layout`

### 3. PostgreSQL
- SQL View (`_auto = False`) for analytics reporting
- `FILTER (WHERE ...)` aggregate functions
- `COALESCE`, `ROUND`, window functions

### 4. REST API & Webhook
- JSON response endpoints (GET/POST)
- Token-based authentication for webhooks
- Callback processing with message logging
- Proper HTTP status codes (200, 400, 403, 404)

### 5. Security
- Access control rules (ir.model.access.csv)
- Per-group permissions (user vs manager)
- CSRF protection on web forms
- Token validation on webhooks

## Interview Talking Points

1. **Analisis Kebutuhan** → Domain yayasan pendidikan: program, pendaftaran, pembayaran
2. **Perancangan Solusi** → Modular design: 3 models, REST API, webhook, website
3. **Development** → Python/ORM di backend, QWeb di frontend, PostgreSQL untuk data
4. **Testing** → API endpoints tested with curl, webhook flow verified end-to-end
5. **Integrasi** → REST API untuk mobile app, webhook untuk payment gateway & SMS
