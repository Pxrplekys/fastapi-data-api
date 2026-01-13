def test_companies_crud(client):
    headers = {"x-api-key": "dev-secret-key"}

    payload = {"name": "Acme", "sector": "AI", "country": "FR", "employees": 10, "is_active": True}
    r = client.post("/companies", json=payload, headers=headers)
    assert r.status_code == 200
    company_id = r.json()["id"]

    r = client.get(f"/companies/{company_id}", headers=headers)
    assert r.status_code == 200
    assert r.json()["name"] == "Acme"

    r = client.get("/companies?country=FR&limit=10&offset=0&sort=-id", headers=headers)
    assert r.status_code == 200
    assert r.json()["total"] >= 1

    r = client.patch(f"/companies/{company_id}", json={"employees": 25}, headers=headers)
    assert r.status_code == 200
    assert r.json()["employees"] == 25

    r = client.delete(f"/companies/{company_id}", headers=headers)
    assert r.status_code == 204
