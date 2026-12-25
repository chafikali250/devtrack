from app import app

def test_page_accueil():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_page_ajout():
    client = app.test_client()
    response = client.get("/add")
    assert response.status_code == 200
