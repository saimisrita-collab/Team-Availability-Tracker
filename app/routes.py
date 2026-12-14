from datetime import datetime,timezone
from flask import Blueprint,jsonify,render_template,request
from sqlalchemy import or_,desc
from app import db,limiter
from app.models import Member,Event
bp=Blueprint("main",__name__)
@bp.get("/")
def home(): return render_template("index.html")
@bp.get("/api/members")
def members():
 q=Member.query; term=request.args.get("q","").strip(); team=request.args.get("team","all"); status=request.args.get("availability","all")
 if term:
  like=f"%{term}%"; q=q.filter(or_(Member.name.ilike(like),Member.role.ilike(like),Member.email.ilike(like)))
 if team!="all": q=q.filter_by(team=team)
 if status=="available": q=q.filter_by(is_available=True)
 if status=="unavailable": q=q.filter_by(is_available=False)
 items=[m.json() for m in q.order_by(Member.name).all()]
 return jsonify(items=items,total=len(items))
@bp.patch("/api/members/<int:mid>/availability")
@limiter.limit("60 per minute")
def toggle(mid):
 m=db.get_or_404(Member,mid); data=request.get_json(silent=True) or {}; value=data.get("is_available")
 if not isinstance(value,bool): return jsonify(error="is_available must be a boolean"),400
 old=m.is_available
 if old!=value:
  m.is_available=value; m.updated_at=datetime.now(timezone.utc)
  db.session.add(Event(member_id=m.id,old_value=old,new_value=value)); db.session.commit()
 return jsonify(member=m.json(),changed=old!=value)
@bp.get("/api/teams")
def teams(): return jsonify(items=[x[0] for x in db.session.query(Member.team).distinct().order_by(Member.team)])
@bp.get("/api/summary")
def summary():
 total=Member.query.count(); yes=Member.query.filter_by(is_available=True).count()
 return jsonify(total=total,available=yes,unavailable=total-yes,rate=round(yes*100/total) if total else 0)
@bp.get("/api/activity")
def activity(): return jsonify(items=[e.json() for e in Event.query.order_by(desc(Event.changed_at)).limit(12)])
