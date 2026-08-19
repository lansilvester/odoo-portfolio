# LearnHub — E-Learning Platform (Odoo 17)

> Portfolio Project — Yayasan Pendidikan Lokon  
> Developer: Lansilvester | Interview Date: 2026

## Overview

Web-based e-learning platform built as an Odoo 17 custom module. Features a tiered/branching curriculum with 2 learning paths (Coding & Networking), 9 courses, and a public-facing website with landing page, curriculum browser, and course detail pages.

## Tech Stack

| Component | Technology |
|---|---|
| ERP Platform | Odoo 17 (Community) |
| Language | Python 3 |
| Database | PostgreSQL 15 |
| Template Engine | QWeb (XML) |
| Container | Docker + Docker Compose |

## Module Structure

```
addons/learn_hub/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── learn_path.py        # Learning path (Coding, Networking)
│   ├── learn_course.py       # Course with prerequisites & branching
│   ├── learn_module.py       # Module within a course
│   └── learn_lesson.py       # Lesson (text/video/lab/quiz)
├── controllers/
│   ├── __init__.py
│   └── main.py               # Website routes
├── views/
│   ├── learn_path_views.xml  # Backend views (tree, form, search)
│   └── website_templates.xml # QWeb website templates
├── data/
│   └── sample_curriculum.xml # Sample curriculum data
└── security/
    └── ir.model.access.csv   # Access control rules
```

## Database Schema

```
learn.path ──1:N──▶ learn.course ──1:N──▶ learn.module ──1:N──▶ learn.lesson
                  (prerequisite_ids)       (estimated_hours)      (lesson_type)
                  (next_course_ids)                              (is_preview)
```

## Website Routes

| Route | Description |
|---|---|
| `/` | Landing page with hero, copywriting, paths, CTA |
| `/curriculum` | All curriculum overview |
| `/curriculum/<path_code>` | Path detail (coding/networking) |
| `/course/<id>` | Course detail with accordion modules |

## Setup

```bash
cd ~/odoo-portfolio
docker compose up -d

# Install module
docker compose exec odoo odoo -d lokon_portfolio \
  -r odoo -w odoo \
  --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons \
  -i learn_hub --stop-after-init
```

**Access:** http://localhost:8069 | Login: admin / admin

## Curriculum

### Coding Path
| Course | Description |
|---|---|
| Python | Syntax, OOP, file handling, API, automation |
| JavaScript | Browser/Node.js, DOM, async, ES6+ |
| PHP | OOP, MVC, Laravel integration |
| React | Hooks, component patterns, Next.js |
| Laravel | MVC, Eloquent, API, deployment |

### Networking Path
| Course | Description |
|---|---|
| Linux Administration | CLI, services, security, shell scripting |
| CCNA (Cisco) | OSI, TCP/IP, routing, switching, VLAN |
| MikroTik | RouterOS, hotspot, bandwidth, firewall |
| AWS Cloud | EC2, S3, VPC, Lambda, deployment |

## Skills Demonstrated

- **Odoo ORM** — 4 custom models, computed fields, relational fields, constraints
- **XML/QWeb** — Backend views + public website templates
- **Docker** — Multi-container setup (Odoo 17 + PostgreSQL 15)
- **Python** — Controllers, computed fields, business logic
- **Curriculum Design** — Tiered learning paths with prerequisite-based branching
