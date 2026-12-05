
from fastapi import FastAPI, HTTPException
from database import get_con
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from models import c_records, u_records, d_records
from logger import logger


# Initialize FastAPI application
app = FastAPI(title="PurchaseHub - Purchase Management API")

# Mount static folder to serve frontend files
app.mount("/static", StaticFiles(directory="static"), name="static")


# -------------------- HOME API --------------------

@app.get("/")
def home():
    """
    Display the PurchaseHub home page.
    """
    logger.info("Home page requested")

    try:
        return FileResponse("static/index.html")

    except Exception:
        logger.exception("Failed to load home page")
        raise HTTPException(
            status_code=500,
            detail="Unable to load home page"
        )


# -------------------- GET API --------------------

@app.get("/purchase")
def get_records():
    """
    Fetch all purchase records from Shopping table.
    """

    conn = None

    try:
        logger.info("GET /purchase - Request received")

        # Establish database connection
        conn = get_con()
        logger.info("Database connection established")

        # Execute SELECT query
        c = conn.cursor()
        c.execute("SELECT * FROM Shopping")

        # Fetch all records
        records = c.fetchall()

        # Convert database records into JSON format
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

        logger.info(
            "GET /purchase - Successfully fetched %d records",
            len(result)
        )

        return result

    except Exception:
        logger.exception("GET /purchase - Failed to fetch records")

        raise HTTPException(
            status_code=500,
            detail="Failed to fetch purchase records"
        )

    finally:
        if conn:
            conn.close()
            logger.info("GET /purchase - Database connection closed")


# -------------------- POST API --------------------

@app.post("/addpurchase")
def add_records(r: c_records):
    """
    Add a new purchase record to Shopping table.
    """

    conn = None

    try:
        logger.info(
            "POST /addpurchase - Request received for purchase ID: %s",
            r.p_id
        )

        # Establish database connection
        conn = get_con()

        # Execute INSERT query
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

        # Save changes in database
        conn.commit()

        logger.info(
            "POST /addpurchase - Purchase ID %s added successfully",
            r.p_id
        )

        return {
            "message": "New purchase added successfully"
        }

    except Exception:
        logger.exception(
            "POST /addpurchase - Failed to add purchase ID: %s",
            r.p_id
        )

        raise HTTPException(
            status_code=500,
            detail="Failed to add purchase"
        )

    finally:
        if conn:
            conn.close()
            logger.info("POST /addpurchase - Database connection closed")


# -------------------- PUT API --------------------

@app.put("/Updatepurchase")
def update_records(r: u_records):
    """
    Update the status of an existing purchase record.
    """

    conn = None

    try:
        logger.info(
            "PUT /Updatepurchase - Request received for purchase ID: %s",
            r.p_id
        )

        # Establish database connection
        conn = get_con()

        # Execute UPDATE query
        c = conn.cursor()

        c.execute(
            "UPDATE Shopping SET p_status = %s WHERE p_id = %s",
            (r.p_status, r.p_id)
        )

        # Save changes in database
        conn.commit()

        logger.info(
            "PUT /Updatepurchase - Purchase ID %s updated successfully",
            r.p_id
        )

        return {
            "message": "Updated successfully"
        }

    except Exception:
        logger.exception(
            "PUT /Updatepurchase - Failed to update purchase ID: %s",
            r.p_id
        )

        raise HTTPException(
            status_code=500,
            detail="Failed to update purchase"
        )

    finally:
        if conn:
            conn.close()
            logger.info("PUT /Updatepurchase - Database connection closed")


# -------------------- DELETE API --------------------

@app.delete("/Deletepurchase")
def delete_records(r: d_records):
    """
    Delete an existing purchase record using purchase ID.
    """

    conn = None

    try:
        logger.info(
            "DELETE /Deletepurchase - Request received for purchase ID: %s",
            r.p_id
        )

        # Establish database connection
        conn = get_con()

        # Execute DELETE query
        c = conn.cursor()

        c.execute(
            "DELETE FROM Shopping WHERE p_id = %s",
            (r.p_id,)
        )

        # Save changes in database
        conn.commit()

        logger.info(
            "DELETE /Deletepurchase - Purchase ID %s deleted successfully",
            r.p_id
        )

        return {
            "message": "Deleted successfully"
        }

    except Exception:
        logger.exception(
            "DELETE /Deletepurchase - Failed to delete purchase ID: %s",
            r.p_id
        )

        raise HTTPException(
            status_code=500,
            detail="Failed to delete purchase"
        )

    finally:
        if conn:
            conn.close()
            logger.info("DELETE /Deletepurchase - Database connection closed")


# -------------------- TOTAL API --------------------

@app.get("/Total")
def total_records():
    """
    Calculate the total amount of all purchase records.
    """

    conn = None

    try:
        logger.info("GET /Total - Request received")

        # Establish database connection
        conn = get_con()

        # Execute SUM query
        c = conn.cursor()

        c.execute("SELECT SUM(p_amount) FROM Shopping")

        # Fetch calculated total
        r = c.fetchall()

        total = r[0][0] if r else None

        logger.info(
            "GET /Total - Total purchase amount calculated: %s",
            total
        )

        return r

    except Exception:
        logger.exception("GET /Total - Failed to calculate total amount")

        raise HTTPException(
            status_code=500,
            detail="Failed to calculate total purchase amount"
        )

    finally:
        if conn:
            conn.close()
            logger.info("GET /Total - Database connection closed")
