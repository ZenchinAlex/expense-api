from fastapi import FastAPI
from pydantic  import BaseModel
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return   psycopg.connect(
                host="localhost",
                port=5432,
                user=os.getenv("POSTGRES_USER"),
                password=os.getenv("POSTGRES_PASSWORD"),
                dbname=os.getenv("POSTGRES_DB")    )


app = FastAPI()

class Expense(BaseModel):
    category: str
    amount: float


@app.post("/expenses")
def create_expense(expense: Expense):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        'INSERT INTO expenses(category,amount) VALUES (%s,%s)',
        (expense.category,expense.amount)
    )
    conn.commit()
    conn.close()
    return expense


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/expenses")
def get_expenses():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM expenses")
    rows = cur.fetchall()
    conn.close()
    return rows


    