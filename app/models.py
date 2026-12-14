from datetime import datetime,timezone
from app import db
def now(): return datetime.now(timezone.utc)
class Member(db.Model):
 id=db.Column(db.Integer,primary_key=True)
 name=db.Column(db.String(100),nullable=False); role=db.Column(db.String(100),nullable=False)
 team=db.Column(db.String(80),nullable=False,index=True); email=db.Column(db.String(160),unique=True,nullable=False)
 color=db.Column(db.String(20),default="#64748b"); is_available=db.Column(db.Boolean,default=True,nullable=False,index=True)
 message=db.Column(db.String(180),default="Available for collaboration",nullable=False)
 updated_at=db.Column(db.DateTime(timezone=True),default=now,nullable=False)
 def json(self): return {"id":self.id,"name":self.name,"role":self.role,"team":self.team,"email":self.email,"color":self.color,"is_available":self.is_available,"message":self.message,"updated_at":self.updated_at.isoformat()}
class Event(db.Model):
 id=db.Column(db.Integer,primary_key=True); member_id=db.Column(db.Integer,db.ForeignKey("member.id"),nullable=False)
 old_value=db.Column(db.Boolean,nullable=False); new_value=db.Column(db.Boolean,nullable=False)
 changed_at=db.Column(db.DateTime(timezone=True),default=now,nullable=False)
 member=db.relationship("Member")
 def json(self): return {"id":self.id,"member_name":self.member.name,"new_value":self.new_value,"changed_at":self.changed_at.isoformat()}
