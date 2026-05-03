 Architecture Overview

This project follows a layered architecture:

Router Layer → Handles HTTP requests and responses
Controller Layer → Contains core business logic
DTO Layer → Handles request/response validation using Pydantic
Model Layer → Defines database schema using ORM

This separation ensures:

Better readability
Easier debugging
Scalability for larger systems
🔧 Setup & Installation
1️⃣ Clone the Repository
git clone https://github.com/BHANU-TEJ-1/task-manager-fastapi.git
cd task-manager-fastapi
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # On Windows
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Configure Environment Variables

Create a .env file in the root directory:

DATABASE_URL=your_database_connection_url
SECRET_KEY=your_secret_key
▶️ Running the Application
uvicorn src.main:app --reload

App will be available at:

http://127.0.0.1:8000
📚 API Documentation

FastAPI provides automatic interactive docs:

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc
🗄️ Database Migrations (Alembic)

Run migrations:

alembic upgrade head

Create new migration:

alembic revision --autogenerate -m "message"
🧠 Key Design Decisions
Modular structure for real-world scalability
DTOs used for strict data validation
Controllers isolate business logic from routes
Utilities centralized for reuse (DB, helpers, constants)
📌 Future Improvements
Add JWT authentication & role-based access
Implement caching (Redis)
Add unit & integration tests
Dockerize the application
CI/CD pipeline integration
