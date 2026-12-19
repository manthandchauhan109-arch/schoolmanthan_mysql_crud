# Schoolmanthan MySQL CRUD App

A simple **CRUD (Create, Read, Update, Delete)** web application built with Python, [Streamlit](https://streamlit.io/), and [MySQL](https://www.mysql.com/) (`mysql-connector-python`) to manage user records in the `schoolmanthan` database.

## Features

- **Sidebar Navigation** to switch between all four CRUD operations:
  - **Create**: Insert a new user record into the `users` table.
  - **Read**: Fetch and display all existing user records.
  - **Update**: Update a user's name by `id` (warns if the ID is not found).
  - **Delete**: Remove a user record by `id` (warns if the ID is not found).
- Automatically creates the `users` table (`id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100)`) if it does not exist.
- Parameterized SQL queries (`%s`) to prevent SQL injection.
- Reads MySQL credentials from environment variables (`MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DATABASE`) instead of hardcoding secrets.

## Project Structure

```text
schoolmanthan_mysql_crud/
├── main.py            # Streamlit CRUD app and MySQL logic
├── .env.example       # Sample environment variables for MySQL connection
├── requirements.txt   # Python dependencies
├── .gitignore         # Git ignore rules
└── README.md          # Project documentation
```

## Database Setup

Make sure a MySQL server is running locally and create the `schoolmanthan` database:

```sql
CREATE DATABASE IF NOT EXISTS schoolmanthan;
```

The `users` table is created automatically when the app starts.

## Getting Started

### Prerequisites

- Python 3.8 or higher
- MySQL server (e.g., MySQL, XAMPP, or WAMP)

### Installation & Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/schoolmanthan_mysql_crud.git
   cd schoolmanthan_mysql_crud
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set your MySQL environment variables (example in PowerShell):
   ```powershell
   $env:MYSQL_HOST="localhost"
   $env:MYSQL_USER="root"
   $env:MYSQL_PASSWORD="your_mysql_password"
   $env:MYSQL_DATABASE="schoolmanthan"
   ```
   *(See `.env.example` for the variable names.)*

4. Run the Streamlit app:
   ```bash
   streamlit run main.py
   ```

5. Open the local URL shown in your terminal (usually `http://localhost:8501`) in a browser.
