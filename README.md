# Point of Sale (POS) System Backend

This is the backend service for a Point of Sale system built with Python, FastAPI, and Appwrite.

## Features

- User authentication and authorization
- Product management
- Inventory tracking
- Sales transactions
- Reporting

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Set up Appwrite:
   - Install Appwrite locally or use cloud instance
   - Create a project
   - Set up collections for users, products, sales, etc.
   - Update .env with your Appwrite credentials

3. Run the server:
   ```
   uvicorn app.main:app --reload
   ```

## API Documentation

Once running, visit http://localhost:8000/docs for interactive API docs.