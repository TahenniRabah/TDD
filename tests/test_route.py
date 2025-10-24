import pytest

from server import app

def test_server_started(client):
    response = client.get('/')
    print(response.status_code)
    assert response.status_code == 200



def test_summary_print_on_email_invalid(client):
    response = client.post('/showSummary',data={"email":"rbh@gmail.com"}, follow_redirects=True)
    assert response.status_code == 404

def test_summary_print_on_email_valid(client):
    response = client.post('/showSummary',data={"email":"john@simplylift.co"}, follow_redirects=True)
    assert response.status_code == 200

def test_book_places_valid_competition_mail(client):
    response = client.get(f"book/{'Spring Festival'}/{'Simply Lift'}",follow_redirects=True)
    assert response.status_code == 200
    assert response.get_data().decode().find("Spring Festival") != -1
    assert response.get_data().decode().find("25") != -1

def test_book_places_invalid_competition_mail(client):
    response = client.get(f"book/{'INCORRECT_COMP'}/{'INCORRECT_EMAIL'}",follow_redirects=False)
    assert response.status_code == 302


@pytest.mark.parametrize("username,password,expected",[
    ("admin","1234",200),
    ("admin","wrong_pass",403),
    ("wrong_username","wrong_pass",403),
    ("wrong_username","1234",403)
])
def test_login_admin_valid_email_password(client,username,password,expected):
    response = client.post("/admin",data={"username":username,'password':password},follow_redirects=True)
    assert response.status_code == expected