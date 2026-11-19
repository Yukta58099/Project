from fastapi import FastAPI
from database import get_con, create_table
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from models import c_records,u_records

app = FastAPI(title="Things to Purchase API",)

app.mount("/static", StaticFiles(directory="static"), name="static")

create_table()


@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.get("/purchase")
def get_records():

    conn = get_con()

    try:
        data = conn.execute(
            "SELECT * FROM Purchase"
        ).fetchall()

        result = [
            {
                "p_id": row[0],
                "p_name": row[1],
                "p_type": row[2],
                "p_amount": row[3],
                "p_status": row[4]
            }
            for row in data
        ]

        return result

    finally:
        conn.close()

@app.post("/addpurchase")
def add_records(r : c_records):
    conn = get_con()
    
    conn.execute("""
            INSERT INTO Purchase
            (p_id, p_name, p_type, p_amount, p_status)
            VALUES (?, ?, ?, ?, ?)
        """, (
            r.p_id,
            r.p_name,
            r.p_type,
            r.p_amount,
            r.p_status
        ))
    conn.commit()
    conn.close()
    return {"message": "New purchase added successfully"}