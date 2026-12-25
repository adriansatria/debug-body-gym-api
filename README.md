# debug-body-gym-api

REST API manajemen gym (member, paket membership, dan subscription) yang dibangun dengan **FastAPI** dan **SQLAlchemy 2.0** di atas database **PostgreSQL**.

## Daftar Isi

- [Teknologi & Library](#teknologi--library)
- [Struktur Folder](#struktur-folder)
- [Dokumentasi Tiap Folder](#dokumentasi-tiap-folder)
- [Konfigurasi](#konfigurasi)
- [Menjalankan Aplikasi](#menjalankan-aplikasi)

## Teknologi & Library

Daftar dependency ada di `requirements.txt`. Versi di bawah adalah yang terpasang di environment saat dokumentasi ini dibuat.

| Library | Versi | Fungsi |
| --- | --- | --- |
| `fastapi[standard]` | 0.168.4 | Framework web untuk membangun REST API, termasuk validasi request dan dokumentasi OpenAPI otomatis. Varian `[standard]` ikut membawa `uvicorn`, `httpx`, dsb. |
| `uvicorn` | 0.58.0 | ASGI server untuk menjalankan aplikasi FastAPI (terpasang via `fastapi[standard]`). |
| `starlette` | 1.11.2 | Fondasi ASGI di bawah FastAPI (routing, request/response, exception). |
| `sqlalchemy` | 2.1.10 | ORM untuk memetakan tabel database ke class Python memakai gaya `Mapped` / `mapped_column` 2.0. |
| `psycopg[binary]` | 3.3.11 | Driver PostgreSQL (psycopg 3) yang dipakai SQLAlchemy lewat dialect `postgresql+psycopg`. |
| `pydantic` | 2.14.4 | Validasi dan serialisasi data (schema request/response). |
| `pydantic-settings` | 2.16.4 | Memuat konfigurasi dari environment variable / file `.env`. |
| `sqlacodegen` | 5.0.1 | Tool untuk men-generate model SQLAlchemy dari database yang sudah ada. |

Instalasi dependency:

```bash
pip install -r requirements.txt
```

## Struktur Folder

```
api-debug-gym/
├── app/
│   ├── __init__.py
│   ├── main.py            # Entry point FastAPI, pendaftaran router & exception handler
│   ├── config.py          # Konfigurasi aplikasi dari .env (pydantic-settings)
│   ├── database.py        # Engine, session, dan Base SQLAlchemy
│   ├── exceptions.py      # Exception handler global (HTTP, validasi, database)
│   ├── models/            # Model ORM SQLAlchemy (representasi tabel)
│   ├── schemas/           # Schema Pydantic (validasi request & bentuk response)
│   ├── repositories/      # Akses data / query ke database
│   └── routers/           # Definisi endpoint API
├── requirements.txt
└── README.md
```

## Dokumentasi Tiap Folder

### `app/` (root aplikasi)

Berisi file inti aplikasi. `main.py` adalah entry point: membuat instance FastAPI, memasang exception handler, dan menggabungkan semua router di bawah prefix `/api`.

```python
# app/main.py
from fastapi import APIRouter, FastAPI

from app.routers import member
from app.exceptions import exceptionHandler

app = FastAPI(title="API Body Gym")
exceptionHandler(app)

api = APIRouter(prefix='/api')
api.include_router(member.router)
app.include_router(api)
```

`database.py` menyiapkan engine, session factory, dan `Base` yang diwarisi semua model. Fungsi `get_db` dipakai sebagai dependency FastAPI agar tiap request punya session sendiri.

```python
# app/database.py
engine = create_engine(settings.database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### `app/models/`

Model ORM SQLAlchemy 2.0 yang memetakan tabel database ke class Python. Satu file per tabel (`member.py`, `membership_plan.py`, `subscription.py`), dan `__init__.py` mengimpor semuanya agar seluruh tabel terdaftar di satu `MetaData` sehingga foreign key bisa di-resolve.

```python
# app/models/__init__.py
from app.models.member import Member
from app.models.membership_plan import MembershipPlan
from app.models.subscription import Subscription

__all__ = [
    "Member",
    "MembershipPlan",
    "Subscription",
]
```

```python
# app/models/member.py
class Member(Base):
    __tablename__ = "members"

    member_id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str | None] = mapped_column(String(100))
    phone: Mapped[str] = mapped_column(String(20))
    join_date: Mapped[date] = mapped_column(Date, server_default=func.current_date())
    trainer_id: Mapped[int]
```

### `app/schemas/`

Schema Pydantic untuk memvalidasi body request dan membentuk response. `member.py` mendefinisikan input (`MemberCreate`) dan output (`MemberResponse`); `response.py` adalah pembungkus response generik yang dipakai semua endpoint.

```python
# app/schemas/response.py
T = TypeVar("T")

class ApiResponse(BaseModel, Generic[T]):
    message: str = "Berhasil"
    data: T | None = None
```

```python
# app/schemas/member.py
class MemberResponse(BaseModel):
    member_id: int
    full_name: str
    email: str
    phone: str | None
    join_date: date | None
    trainer_id: int | None

    model_config = ConfigDict(from_attributes=True)
```

### `app/repositories/`

Lapisan akses data: menerima `Session` dan menjalankan query, terpisah dari logika HTTP. Membuat router tetap tipis dan query mudah dipakai ulang.

```python
# app/repositories/member.py
def fetch(db: Session, member_id: int) -> Member | None:
  query = select(Member).where(Member.member_id == member_id)
  return db.scalars(query).first()

def store(db: Session, data: MemberCreate) -> Member:
  row = Member(**data.model_dump(exclude_unset=True))
  db.add(row)
  db.commit()
  db.refresh(row)
  return row
```

### `app/routers/`

Mendefinisikan endpoint API. Tiap router memakai dependency `get_db` untuk session dan `ApiResponse` untuk bentuk response yang konsisten. Dependency `findById` memusatkan pengecekan "data tidak ditemukan" (404).

```python
# app/routers/member.py
@router.get("", response_model=ApiResponse[list[MemberResponse]])
def fetch(db: DB):
  return ApiResponse(message="Data berhasil dimuat", data=member.fetchAll(db))


def findById(member_id: Annotated[int, Path(ge=1)], db: DB) -> Member:
    row = member.fetch(db, member_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Data member tidak ditemukan")
    return row
```

### `app/exceptions.py`

Exception handler global yang menyeragamkan format error: `HTTPException`, error validasi request (422), dan pelanggaran constraint database (`IntegrityError`, 409) diterjemahkan ke pesan yang mudah dibaca.

```python
# app/exceptions.py
@app.exception_handler(IntegrityError)
def error_database(request: Request, exc: IntegrityError):
    kode = getattr(exc.orig, "sqlstate", None)
    pesan = PESAN_DATABASE.get(kode, "Data melanggar aturan database")
    return JSONResponse(status_code=409, content={"message": pesan, "data": None})
```

### `app/config.py`

Memuat konfigurasi dari file `.env` memakai `pydantic-settings`, lalu menyusun `database_url` untuk SQLAlchemy.

```python
# app/config.py
class Settings(BaseSettings):
    db_user: str
    db_password: str
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
```

## Konfigurasi

Buat file `.env` di root project:

```env
DB_USER=postgres
DB_PASSWORD=secret
DB_HOST=localhost
DB_PORT=5432
DB_NAME=gym
```

## Menjalankan Aplikasi

### 1. Virtual environment (venv)

```bash
# Buat virtual environment (cukup sekali)
python -m venv .venv

# Aktifkan — macOS / Linux (zsh atau bash)
source .venv/bin/activate

# Aktifkan — Windows PowerShell
# .venv\Scripts\Activate.ps1

# Setelah aktif, prompt diawali (.venv). Untuk keluar: deactivate
```

### 2. Install dependency

```bash
pip install -r requirements.txt
```

### 3. Jalankan project

```bash
# Mode pengembangan dengan auto-reload
fastapi dev app/main.py

# Alternatif: langsung lewat uvicorn
uvicorn app.main:app --reload
```

Setelah berjalan, dokumentasi interaktif tersedia di:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
