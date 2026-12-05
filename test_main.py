
import pytest
from fastapi.testclient import TestClient
import main

client = TestClient(main.app)


# Mock database cursor
class MockCursor:

    def execute(self, query, params=None):
        self.query = query
        self.params = params

    def fetchall(self):
        return [
            (1, "Personal", 500, "Shoes", "Pending"),
            (2, "Office", 1000, "Laptop", "Purchased")
        ]


# Mock database connection
class MockConnection:

    def cursor(self):
        return MockCursor()

    def commit(self):
        pass

    def close(self):
        pass


# Test 1: GET all purchase records
def test_get_records(monkeypatch):

    monkeypatch.setattr(main, "get_con", lambda: MockConnection())

    response = client.get("/purchase")

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["p_id"] == 1
    assert response.json()[0]["p_name"] == "Shoes"


# Test 2: POST add new purchase
def test_add_records(monkeypatch):

    monkeypatch.setattr(main, "get_con", lambda: MockConnection())

    data = {
        "p_id": 3,
        "p_name": "Mobile",
        "p_type": "Personal",
        "p_amount": 15000,
        "p_status": "Pending"
    }

    response = client.post("/addpurchase", json=data)

    assert response.status_code == 200
    assert response.json() == {
        "message": "New purchase added successfully"
    }


# Test 3: PUT update purchase status
def test_update_records(monkeypatch):

    monkeypatch.setattr(main, "get_con", lambda: MockConnection())

    data = {
        "p_id": 1,
        "p_status": "Purchased"
    }

    response = client.put("/Updatepurchase", json=data)

    assert response.status_code == 200
    assert response.json() == {
        "message": "Updated successfully"
    }


# Test 4: DELETE purchase record
def test_delete_records(monkeypatch):

    monkeypatch.setattr(main, "get_con", lambda: MockConnection())

    data = {
        "p_id": 1
    }

    response = client.request(
        "DELETE",
        "/Deletepurchase",
        json=data
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": "Deleted successfully"
    }


# Test 5: GET total purchase amount
def test_total_records(monkeypatch):

    class TotalCursor:

        def execute(self, query, params=None):
            pass

        def fetchall(self):
            return [(1500,)]

    class TotalConnection:

        def cursor(self):
            return TotalCursor()

        def close(self):
            pass

    monkeypatch.setattr(
        main,
        "get_con",
        lambda: TotalConnection()
    )

    response = client.get("/Total")

    assert response.status_code == 200
    assert response.json() == [[1500]]
