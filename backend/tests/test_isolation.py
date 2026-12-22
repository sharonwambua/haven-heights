from .test_api import TestClient, app, auth


def test_landlords_cannot_see_each_other():
    with TestClient(app) as c:
        def landlord(phone):
            r = c.post("/auth/register", json={"name": "Owner", "phone": phone,
                                               "password": "password123", "estate_name": "Est"})
            assert r.status_code == 201, r.text
            return auth(r.json()["access_token"])
        a, b = landlord("0744000001"), landlord("0744000002")
        body = {"name": "Ten Ant", "phone": "0755000001", "unit_number": "Z1", "move_in_date": "2026-11-01", "initial_meter_reading": 1}
        tid = c.post("/tenants", json=body, headers=a).json()["tenant"]["tenancy_id"]
        c.post("/announcements", json={"title": "Hello", "body": "World", "category": "GENERAL"}, headers=a)
        for path in ("/tenants", "/bills", "/requests", "/announcements"):
            assert c.get(path, headers=b).json() == [], path
        for path in (f"/tenants/{tid}", f"/tenants/{tid}/readings"):
            assert c.get(path, headers=b).status_code == 404, path
        assert c.get("/overview", headers=b).json()["tenants"] == 0
        assert c.post("/tenants", json={**body, "phone": "0755000002"}, headers=b).status_code == 201
