from app import db
from app.models import Member
DATA=[
("Aarav Mehta","Product Designer","Design","aarav@demo.test","#a78bfa",True,"Open to design reviews"),
("Maya Iyer","Frontend Engineer","Engineering","maya@demo.test","#f59e0b",True,"Building the new workspace"),
("Rohan Kapoor","Backend Engineer","Engineering","rohan@demo.test","#38bdf8",False,"Deep work until 3 PM"),
("Ananya Rao","Product Manager","Product","ananya@demo.test","#fb7185",True,"Available for quick syncs"),
("Kabir Shah","Data Analyst","Data","kabir@demo.test","#34d399",False,"Focus time"),
("Diya Nair","QA Engineer","Engineering","diya@demo.test","#a78bfa",True,"Reviewing release candidate"),
("Ishaan Das","UX Researcher","Design","ishaan@demo.test","#f97316",True,"Available"),
("Sara Khan","Growth Lead","Marketing","sara@demo.test","#2dd4bf",False,"In a customer interview")]
def seed():
 if Member.query.first(): return
 for row in DATA: db.session.add(Member(name=row[0],role=row[1],team=row[2],email=row[3],color=row[4],is_available=row[5],message=row[6]))
 db.session.commit()
