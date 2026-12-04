from fastapi import FastAPI, HTTPException
from database import get_con
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from models import c_records,u_records,d_records

app = FastAPI(title="Things to Purchase API",)

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.get("/purchase")
def get_records():

    
    try:
        conn = get_con()
        
        c = conn.cursor()
        c.execute(
            "SELECT * FROM Shopping"
        )
        records=c.fetchall()

        result = [
            {
                "p_id": row[0],
                "p_name": row[3],
                "p_type": row[1],
                "p_amount": row[2],
                "p_status": row[4]
            }
            for row in records
        ]

        return result
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

    finally:
        if conn:    
            conn.close()

@app.post("/addpurchase")
def add_records(r : c_records):

    try:
        conn = get_con()
        c = conn.cursor()
        c.execute("""
                INSERT INTO Shopping
                (p_id, p_name, p_type, p_amount, p_status)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                r.p_id,
                r.p_name,
                r.p_type,
                r.p_amount,
                r.p_status
            ))
        conn.commit()
        return {"message": "New purchase added successfully"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if conn:
            conn.close()
    

@app.put("/Updatepurchase")
def update_records(r : u_records):

    try:
        conn = get_con()
        c = conn.cursor()
        c.execute(""" Update Shopping Set p_status = %s where p_id = %s""" , (r.p_status,r.p_id))
        conn.commit()
        return{"message":"Updated successfully"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        
    
    finally:
        if conn:
            conn.close()
    


@app.delete("/Deletepurchase")
def delete_records(r : d_records):
    try:
        conn = get_con()
        c = conn.cursor()
        c.execute(""" Delete from Shopping where p_id = %s""" , (r.p_id))
        conn.commit()

        return{"message":"Deleted successfully"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if conn:
            conn.close()
    

@app.get("/Total")
def total_records():

    try:
        conn = get_con()
        c = conn.cursor()
        c.execute(""" Select Sum(p_amount) from Shopping""")
        r = c.fetchall()
        return r
        

    except Exception as e:
        raise HTTPException(status_code = 500 , detail=str(e))
        

    finally:
        if conn:
            conn.close()
    