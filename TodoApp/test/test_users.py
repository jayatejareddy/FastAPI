from TodoApp.routers.users import get_current_user,get_db
from fastapi import status
from TodoApp.test.utils import *


app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user





def test_retrun_user(test_user):
    response = client.get("/users")
    assert response.status_code==status.HTTP_200_OK
    assert response.json()['username'] == 'Oxide'
    assert response.json()['email'] == 'oxide@die.com'
    assert response.json()['first_name'] == 'Oxide'
    assert response.json()['last_name'] == 'Die'
    assert response.json()['role'] == 'admin'


def test_change_password_success(test_user):
    response = client.patch("/users/changepass/1", json={"password": "iamoxide",
                                                  "new_password": "newpassword"})
    assert response.status_code == status.HTTP_200_OK


def test_change_password_invalid_current_password(test_user):
    response = client.patch("/users/changepass/1", json={"password": "wrong_password",
                                                  "new_password": "newpassword"})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {'detail': 'password doesnt match'}