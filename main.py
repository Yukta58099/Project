
from fastapi import FastAPI, HTTPException
from database import get_con
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# Import Pydantic models for request body validation
from models import c_records, u_records, d_records


# Initialize FastAPI application
app = FastAPI(title="PurchaseHub")


# Mount static folder to serve frontend CSS, JS and other static files
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home():
    """
    Display the home page of the application.

    Returns:
        FileResponse: Serves the static HTML file.
    """
    return FileResponse("static/index.html")


# -------------------- GET API --------------------

@app.get("/purchase")
def get_records():
    """
    Fetch all purchase records from the Shopping table.

    Returns:
        list: A list of purchase records in JSON format.

    Raises:
        HTTPException: Returns status code 500 if a database error occurs.
    """
    conn = None

    try:
        # Establish database connection
        conn = get_con()

        # Create cursor to execute SQL queries
        c = conn.cursor()

        # Fetch all records from Shopping table
        c.execute("SELECT * FROM Shopping")
        records = c.fetchall()

        # Convert database rows into a list of dictionaries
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
        # Handle database or query execution errors
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        # Close database connection after execution
        if conn:
            conn.close()


# -------------------- POST API --------------------

@app.post("/addpurchase")
def add_records(r: c_records):
    """
    Insert a new purchase record into the Shopping table.

    Args:
        r (c_records): Purchase details received in the request body.

    Returns:
        dict: Success message after inserting the record.

    Raises:
        HTTPException: Returns status code 500 if insertion fails.
    """
    conn = None

    try:
        # Establish database connection
        conn = get_con()

        # Create cursor to execute SQL queries
        c = conn.cursor()

        # Insert new purchase details into Shopping table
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

        # Save changes permanently in the database
        conn.commit()

        return {"message": "New purchase added successfully"}

    except Exception as e:
        # Handle database insertion errors
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        # Close database connection
        if conn:
            conn.close()


# -------------------- PUT API --------------------

@app.put("/Updatepurchase")
def update_records(r: u_records):
    """
    Update the status of an existing purchase using its ID.

    Args:
        r (u_records): Purchase ID and updated status.

    Returns:
        dict: Success message after updating the record.

    Raises:
        HTTPException: Returns status code 500 if update fails.
    """
    conn = None

    try:
        # Establish database connection
        conn = get_con()

        # Create cursor to execute SQL queries
        c = conn.cursor()

        # Update purchase status for the given purchase ID
        c.execute(
            "UPDATE Shopping SET p_status = %s WHERE p_id = %s",
            (r.p_status, r.p_id)
        )

        # Save changes permanently in the database
        conn.commit()

        return {"message": "Updated successfully"}

    except Exception as e:
        # Handle database update errors
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        # Close database connection
        if conn:
            conn.close()


# -------------------- DELETE API --------------------

@app.delete("/Deletepurchase")
def delete_records(r: d_records):
    """
    Delete a purchase record using its purchase ID.

    Args:
        r (d_records): Purchase ID received in the request body.

    Returns:
        dict: Success message after deleting the record.

    Raises:
        HTTPException: Returns status code 500 if deletion fails.
    """
    conn = None

    try:
        # Establish database connection
        conn = get_con()

        # Create cursor to execute SQL queries
        c = conn.cursor()

        # Delete purchase record matching the given ID
        c.execute(
            "DELETE FROM Shopping WHERE p_id = %s",
            (r.p_id,)
        )

        # Save deletion permanently in the database
        conn.commit()

        return {"message": "Deleted successfully"}

    except Exception as e:
        # Handle database deletion errors
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        # Close database connection
        if conn:
            conn.close()


# -------------------- GET TOTAL API --------------------

@app.get("/Total")
def total_records():
    """
    Calculate the total amount of all purchase records.

    Returns:
        list: The sum of all purchase amounts.

    Raises:
        HTTPException: Returns status code 500 if calculation fails.
    """
    conn = None

    try:
        # Establish database connection
        conn = get_con()

        # Create cursor to execute SQL queries
        c = conn.cursor()

        # Calculate the total amount of all purchases
        c.execute("SELECT SUM(p_amount) FROM Shopping")

        # Fetch the calculated total amount
        r = c.fetchall()

        return r

    except Exception as e:
        # Handle database calculation errors
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        # Close database connection
        if conn:
            conn.close()
