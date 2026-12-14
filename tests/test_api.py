import pytest
from app import create_app,db
from app.models import Member,Event
@pytest.fixture()
def client():
 app=create_app({"TESTING":True,"SQLALCHEMY_DATABASE_URI":"sqlite://","RATELIMIT_ENABLED":False})
 with app.test_client() as c: yield c
 with app.app_context(): db.drop_all()
def test_summary(client):
 d=client.get("/api/summary").get_json();assert d["total"]==8;assert d["available"]+d["unavailable"]==8
def test_toggle_persists_and_audits(client):
 mid=client.get("/api/members").get_json()["items"][0]["id"]
 old=next(x for x in client.get("/api/members").get_json()["items"] if x["id"]==mid)["is_available"]
 r=client.patch(f"/api/members/{mid}/availability",json={"is_available":not old})
 assert r.status_code==200 and r.get_json()["member"]["is_available"] is (not old)
 with client.application.app_context(): assert Event.query.filter_by(member_id=mid).count()==1
def test_boolean_validation(client):
 mid=client.get("/api/members").get_json()["items"][0]["id"]
 assert client.patch(f"/api/members/{mid}/availability",json={"is_available":"yes"}).status_code==400
