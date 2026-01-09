from http.client import responses

from fastapi.testclient import TestClient
from app.main import app

#Create a TestClient for the FastAPI app
#Notice we're wrapping the app instance from main.py
client = TestClient(app)

# This test suite tests create_user. We'll see a green test, red test, and a mocked test
# Green test - test that the function behaves as expected with valid user input
# Read test - test the function raises the appropriate exception ext. with INVALID user input
# Mocked test - We'll use a "mock" for the user database do we don't manipulate real data

USER = {
    "username": "testusername",
    "password": "passwordtest",
    "email": "testemail@email.com"
}

# Green test
def test_create_user_success():
    # Send a real post request to create a user, and save the response
    response = client.post(
        "/users/", #the endpoint create_user() lives at
        json=USER
    )

    # Assert that the response is what we expect( status code, message, returned data)
    assert response.status_code == 201

    # Parse the JSON response body
    data = response.json()

    assert "message" in data # assert the message key exists in the first place
    assert data.get("message") == "testusername created successfully"
    assert data.get("inserted_user", {}).get("username") == "testusername"
    # We then use .get() on the returned data since it's a JSON object (not a UserModel)


# Here's one of many possible red tests(duplicate username)
def test_create_user_with_duplicate_usersname():
    # Send two post requests, with share a value for username (which should raise an exception)
    client.post(
        url="/users/",
        json=USER
    )
    # NOTE: We onl want to save this response, since we're testing the error message
    response = client.post(
        url="/users/",
        json=USER
    )
    data = response.json()
    # Assert the 400 status code and the error message
    assert response.status_code == 400
    assert data.get("message") == "Something happened while handling your request: Username taken. Choose another!"

 # NOTE on mocking: In a  real app, we definitively don't always want to hit a real database
 # Sometimes, we just want to test the logic AROUND the actual DB, without manipulating real data
def test_create_user_success_mock(mocker):
     # Mock the user_database to be an empty dict
     mock_db = {}
     mocker.patch("app.routers.users.user_database", mock_db)

     response = client.post(
         url="/users/",
         json=USER
     )
     assert response.status_code == 201
     data = response.json()
     assert data.get("message") == "testusername created successfully"
     assert len(mock_db) == 1
