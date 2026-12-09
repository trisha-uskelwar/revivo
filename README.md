  # Revivo — AI-Powered Product Care & Repair Assistant

Revivo is an AI-powered product care and repair assistant designed to help users maintain household appliances, track warranties, manage maintenance schedules, record repair expenses, and troubleshoot product issues.

It combines Python, MySQL, Google's Gemini API, and Retrieval-Augmented Generation (RAG) to provide product-specific assistance grounded in uploaded manufacturer manuals.

## Key Features

- **Product Management:** Register, view, update, and delete household products.
- **Warranty Tracking:** Identify products with warranties approaching expiration.
- **Maintenance Management:** Create and manage maintenance schedules and identify overdue tasks.
- **Repair History:** Record product issues, repair dates, technician notes, and repair costs.
- **Dashboard Analytics:** View warranty alerts, overdue maintenance, and total repair costs.
- **AI Troubleshooting:** Generate troubleshooting suggestions using Google's Gemini API.
- **Manual-Based RAG:** Upload PDF product manuals, extract and chunk their text, generate embeddings, and retrieve relevant information through semantic search.
- **Product-Specific Knowledge Retrieval:** Associate uploaded manuals with MySQL product records so questions retrieve information from the relevant product's manual.
- **Source References:** Return the filename, page number, and similarity score of retrieved manual excerpts.
- **Safety-Aware Responses:** Prioritize safe preliminary checks and recommend qualified technicians for hazardous repairs.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Database | MySQL |
| ORM | SQLAlchemy |
| AI Model | Google Gemini API |
| Embeddings | Gemini Embedding API |
| RAG | Text extraction, chunking, embeddings, cosine similarity |
| PDF Processing | pypdf |
| API Testing | FastAPI Swagger UI |
| Version Control | Git and GitHub |

## Architecture

```text
                 User / API Client
                        |
                        v
                 FastAPI Backend
                        |
          +-------------+-------------+
          |             |             |
          v             v             v
      Products      Maintenance     Repairs
          |             |             |
          +-------------+-------------+
                        |
                        v
                   MySQL Database
                        |
          +-------------+-------------+
          |                           |
          v                           v
    Dashboard APIs              Product Records
                                      |
                                      v
                               Knowledge API
                                      |
                                      v
                              PDF Manual Upload
                                      |
                                      v
                              Text Extraction
                                      |
                                      v
                               Text Chunking
                                      |
                                      v
                              Gemini Embeddings
                                      |
                                      v
                           Local JSON Vector Store
                                      |
                                      v
                           Semantic Retrieval
                                      |
                                      v
                               Gemini LLM
                                      |
                                      v
                          Answer + Source References
```

## How the RAG Pipeline Works

1. A user uploads a product manual in PDF format and supplies its registered product ID.
2. The backend extracts text from the PDF using pypdf.
3. Extracted text is divided into overlapping chunks.
4. Gemini generates vector embeddings for each chunk.
5. The chunks, embeddings, source filename, page number, and product ID are stored in a local JSON vector store.
6. When a user asks a question, the question is converted into an embedding.
7. Cosine similarity ranks the stored chunks belonging to that specific product.
8. The most relevant excerpts are supplied to Gemini as context.
9. Gemini generates an answer and the API returns the relevant source references.

## Project Structure

```text
revivo/
|
|-- backend/
|   |-- app/
|   |   |-- routes/
|   |   |   |-- products.py
|   |   |   |-- maintenance.py
|   |   |   |-- repairs.py
|   |   |   |-- assistant.py
|   |   |   |-- dashboard.py
|   |   |   |-- knowledge.py
|   |   |
|   |   |-- services/
|   |   |   |-- gemini.py
|   |   |   |-- rag.py
|   |   |
|   |   |-- database.py
|   |   |-- models.py
|   |   |-- schemas.py
|   |   |-- main.py
|   |
|   |-- data/
|
|-- database/
|   |-- schema.sql
|   |-- sampledata.sql
|   |-- queries.sql
|
|-- docs/
|
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/trisha-uskelwar/revivo.git
cd revivo
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Create the database and tables by executing:

```sql
SOURCE database/schema.sql;
```

Load the sample records:

```sql
SOURCE database/sampledata.sql;
```

The project uses MySQL. Ensure your MySQL server is running before starting the backend.

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=revivo_db

GEMINI_API_KEY=your_gemini_api_key
```

Never commit your `.env` file or expose API keys publicly.

### 6. Start the backend

```bash
uvicorn backend.app.main:app --reload
```

On Windows, if Uvicorn is not recognized, use:

```powershell
python -m uvicorn backend.app.main:app --reload
```

### 7. Open API documentation

Visit:

http://127.0.0.1:8000/docs

FastAPI Swagger UI provides interactive documentation and testing for the available endpoints.

## API Endpoints

| Module | Method | Endpoint | Purpose |
|---|---|---|---|
| Health | GET | `/health` | Check backend and database health |
| Products | POST | `/products/` | Register a product |
| Products | GET | `/products/` | Retrieve products |
| Products | GET | `/products/{product_id}` | Retrieve a product |
| Products | PUT | `/products/{product_id}` | Update a product |
| Products | DELETE | `/products/{product_id}` | Delete a product |
| Maintenance | POST | `/maintenance/` | Add maintenance record |
| Maintenance | GET | `/maintenance/` | Retrieve maintenance records |
| Repairs | POST | `/repairs/` | Add repair record |
| Repairs | GET | `/repairs/` | Retrieve repair records |
| AI Assistant | POST | `/assistant/troubleshoot` | AI troubleshooting |
| Dashboard | GET | `/dashboard/warranty-alerts` | Upcoming warranty expirations |
| Dashboard | GET | `/dashboard/overdue-maintenance` | Overdue maintenance |
| Dashboard | GET | `/dashboard/repair-costs` | Repair cost analytics |
| Knowledge Base | POST | `/knowledge/upload` | Upload and index a product manual |
| Knowledge Base | POST | `/knowledge/ask` | Ask product-specific manual questions |

Additional GET, PUT, and DELETE endpoints are available for maintenance and repair records.

## Example: Upload a Product Manual

`POST /knowledge/upload`

Multipart form fields:

- `product_id`: Registered product ID
- `file`: Product manual in PDF format

## Example: Ask a Manual-Based Question

`POST /knowledge/ask`

```json
{
  "product_id": 1,
  "question": "What should I do if my refrigerator is not cooling properly?"
}
```

The response contains an AI-generated answer and the retrieved manual source references.

## SQL Concepts Demonstrated

The project includes SQL queries demonstrating:

- Database and table creation
- Primary and foreign keys
- Relational data modelling
- INSERT and UPDATE operations
- INNER JOIN and LEFT JOIN
- Aggregate functions such as SUM and COUNT
- GROUP BY
- Date filtering and warranty queries

## Future Enhancements

- React-based user interface
- Cloud deployment
- Persistent vector database
- User authentication and role-based access
- Repair-versus-replace recommendations
- Support for additional appliance categories and manuals

## Project Status

The Python backend, MySQL integration, CRUD APIs, dashboard analytics, Gemini troubleshooting, and product-specific PDF-based RAG workflow have been implemented and tested locally.

The frontend and cloud deployment are planned enhancements.

## Author

Trisha Uskelwar

GitHub: github.com/trisha-uskelwar