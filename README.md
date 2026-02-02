

# 🚀 FastAPI User Authentication with JWT

A **FastAPI-based backend project** implementing **secure user authentication and authorization** using **JWT (JSON Web Tokens)**.
The application supports **user registration**, **login with username or email**, **password hashing**, and **JWT-protected routes** following clean architecture principles.

---

## 📌 Features

* ✅ User registration with hashed passwords (bcrypt)
* ✅ Login using **username or email + password**
* ✅ JWT-based authentication
* ✅ OAuth2 password flow (Swagger Authorize button)
* ✅ Protected routes using dependencies
* ✅ Clean project structure (routers, core, crud, models, schemas)
* ✅ Database migrations with Alembic
* ✅ Environment-based configuration

---

## 🧠 Authentication Flow (JWT)

1. User registers (`POST /users`)
2. Password is **hashed** before storing in DB
3. User logs in (`POST /auth/login`)
4. Server verifies credentials
5. Server generates **JWT access token**
6. Client sends token in headers:

   ```
   Authorization: Bearer <token>
   ```
7. Protected APIs validate token and allow access

---

## 🛠️ Tech Stack

* **Backend**: FastAPI
* **Database**: MySQL (SQLAlchemy ORM)
* **Auth**: JWT + OAuth2
* **Security**: Passlib (bcrypt)
* **Migrations**: Alembic
* **Environment**: python-dotenv
* **Docs**: Swagger UI (auto-generated)

---

## 📂 Project Structure

```
Fastapi-app/
│
├── main.py                 # App entry point
├── core/                   # Core logic (DB, JWT, security)
├── routers/                # API routes
├── crud/                   # Database operations
├── models/                 # SQLAlchemy models
├── schemas/                # Pydantic schemas
├── alembic/                # Database migrations
├── requirements.txt
├── .env                    # Environment variables (ignored in git)
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Payal149/fastapi-user-auth-jwt.git
cd fastapi-user-auth-jwt
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure environment variables

Create a `.env` file:

```env
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/db_name
SECRET_KEY=your-secret-key
```

### 5️⃣ Run migrations

```bash
alembic upgrade head
```

### 6️⃣ Start the server

```bash
uvicorn main:app --reload
```

---

## 🔐 API Usage

### Login

```
POST /auth/login
```

Use Swagger **Authorize** button to enter:

* username (or email)
* password

---

### Protected Route Example

```
GET /users
Authorization: Bearer <JWT_TOKEN>
```

---

## 📘 Swagger Documentation

Once the server is running, open:

```
http://127.0.0.1:8000/docs
```

You can:

* Test all APIs
* Use the **Authorize** button
* View request/response schemas

---

## 🔒 Security Notes

* Passwords are **never stored in plain text**
* `.env` file is excluded from GitHub
* JWT tokens have expiration
* Protected routes require valid tokens

---

## 🧑‍💻 Author

**Payal**
Backend Developer | FastAPI | Python

---

## 📄 License

This project is for learning and demonstration purposes.

---

### ✅ What to do now

1. Save this as `README.md`
2. Commit it:

```bash
git add README.md
git commit -m "Add project README"
git push
```
