# FastAPI Database Project

โปรเจ็กต์นี้เป็นตัวอย่างการสร้าง RESTful API ด้วย **FastAPI** โดยเชื่อมต่อกับฐานข้อมูล **PostgreSQL** ผ่าน **SQLAlchemy (Async)** และจัดการ Database Migration ด้วย **Alembic**

## Technology Stack

- **Python 3.10+**
- **FastAPI**: Web framework ประสิทธิภาพสูง
- **PostgreSQL**: ฐานข้อมูล Relational Database
- **SQLAlchemy (Async)**: ORM สำหรับจัดการฐานข้อมูลแบบ Asynchronous
- **Alembic**: เครื่องมือสำหรับทำ Database Migration
- **Pydantic**: ใช้สำหรับตรวจสอบความถูกต้องของข้อมูล (Data Validation)
- **UV**: Package manager สำหรับ Python ที่ทำงานได้รวดเร็ว

## โครงสร้างโปรเจ็กต์ (Project Structure)

```plaintext
fastapi-db/
├── alembic/                    # โฟลเดอร์ที่ Auto Generate มาจาก Alembic
├── app/                        # โฟลเดอร์หลักเก็บ Source Code
│   ├── __init__.py
│   ├── main.py                 # จุดเริ่มต้นของโปรแกรม (Entry Point)
│   ├── api/                    # เก็บส่วนของ API Router (URLs)
│   │   ├── __init__.py
│   │   └── v1/                 # แยก Version API (เผื่ออนาคตมี v2)
│   │       ├── __init__.py
│   │       ├── api.py          # รวม Router ทั้งหมดของ v1
│   │       └── endpoints/      # แยกไฟล์ตาม Feature (เช่น users, items)
│   │           ├── __init__.py
│   │           ├── items.py
│   │           └── users.py
│   ├── core/                   # การตั้งค่าหลักของระบบ
│   │   ├── __init__.py
│   │   ├── config.py           # โหลด Environment Variables (.env)
│   ├── db/                     # เกี่ยวกับ Database
│   │   ├── __init__.py
│   │   └── base.py             # รวม Model ทั้งหมดให้ Alembic เห็น
│   │   ├── session.py          # สร้าง Engine และ SessionLocal
│   ├── models/                 # เก็บ Database Models (SQLAlchemy)
│   │   ├── __init__.py
│   │   ├── base_class.py       # Base Class สำหรับ Model
│   │   ├── item.py             # ตาราง Item
│   │   └── user.py             # ตาราง User
│   ├── schemas/                # เก็บ Pydantic Models (Request/Response)
│   │   ├── __init__.py
│   │   ├── item.py             # Schema ของ Item (Create, Response, Update)
│   │   └── user.py             # Schema ของ User (Create, Response, Update)
│   └── services/               # เก็บ Business Logic (ทำงานกับ DB)
│       ├── __init__.py
│       ├── item_service.py     # ฟังก์ชัน create_item, get_item
│       └── user_service.py     # ฟังก์ชัน create_user, get_user
├── alembic.ini                 # Config ของ Alembic
├── .env                        # เก็บความลับ (DB URL, Secret Key)
├── .env.example                # ตัวอย่างไฟล์ Config
├── .gitignore                  # ไฟล์ที่ไม่เอาขึ้น Git
├── pyproject.toml              # ไฟล์จัดการ Package ของ uv
├── README.md                   # ไฟล์เอกสารโปรเจ็กต์
└── uv.lock                     # ไฟล์ Lock version ของ uv
```

## การติดตั้งและเริ่มต้นใช้งาน (Installation & Setup)

### 1. สิ่งที่ต้องมี (Prerequisites)
- Python 3.10 ขึ้นไป
- PostgreSQL Database
- [uv](https://github.com/astral-sh/uv) (ติดตั้งผ่าน `pip install uv` หรือวิธีอื่น)

### 2. ติดตั้ง Dependencies
ใช้คำสั่ง `uv` เพื่อติดตั้งไลบรารีที่จำเป็น:
```bash
uv sync
```
หรือติดตั้งทีละตัว:
```bash
uv add fastapi uvicorn sqlalchemy asyncpg alembic pydantic pydantic-settings cryptography scalar-fastapi
```

### 3. ตั้งค่าฐานข้อมูล (Database Configuration)
1. สร้าง Database ใน PostgreSQL:
   ```sql
   CREATE DATABASE fastapi_db;
   ```
2. สร้างไฟล์ `.env` จาก `.env.example`:
   ```bash
   cp .env.example .env
   ```
   (สำหรับ Windows ใช้ `copy .env.example .env`)
3. แก้ไขไฟล์ `.env` และใส่ค่าการเชื่อมต่อฐานข้อมูล:
   ```ini
   DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/fastapi_db
   ```

### 4. การทำ Migration (Database Migration)
สร้างตารางในฐานข้อมูลโดยใช้ Alembic:

1. สร้าง Migration Script:
   ```bash
   uv run alembic revision --autogenerate -m "Init tables"
   ```
2. อัปเดตฐานข้อมูล (Apply Migration):
   ```bash
   uv run alembic upgrade head
   ```

## การรันโปรแกรม (Running the Application)

รัน Server ด้วย Uvicorn:
```bash
uv run uvicorn app.main:app --reload
```

- **API URL**: `http://localhost:8000`
- **API Documentation (Scalar)**: `http://localhost:8000/scalar`
- **OpenAPI JSON**: `http://localhost:8000/openapi.json`
