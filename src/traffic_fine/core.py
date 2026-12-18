"""Core of ARA 1534 Traffic Fine Guide (stdlib only, offline)."""
EXAMPLE={'referenceDate': '2026-12-18', 'fines': [{'code': '745-50', 'description': 'Speeding up to 20% over the limit', 'severity': 'medium', 'points': 4, 'amount': 130.16, 'dueDate': '2026-12-28', 'status': 'open'}, {'code': '605-01', 'description': 'Running a red light', 'severity': 'very serious', 'points': 7, 'amount': 293.47, 'dueDate': '2027-01-09', 'status': 'appeal'}, {'code': '554-11', 'description': 'Parking in a prohibited place', 'severity': 'medium', 'points': 4, 'amount': 130.16, 'dueDate': '2026-12-20', 'status': 'open'}]}

from datetime import date
def _d(s): return date.fromisoformat(str(s))
def analyze(data):
    if not isinstance(data,dict): raise ValueError("input must be an object")
    fines=data.get("fines"); ref=_d(data.get("referenceDate","2026-12-18"))
    if not isinstance(fines,list) or not fines: raise ValueError("fines must be a non-empty list")
    items=[]; points=0; total=0.0; discounted=0.0; warnings=[]
    for f in fines:
        pts=int(f.get("points",0)); amt=float(f.get("amount",0))
        if pts<0 or amt<0: raise ValueError("points/amount must be >=0")
        due=_d(f["dueDate"]); days=(due-ref).days; status=str(f.get("status","open"))
        points+=pts; total+=amt
        # Illustrative 20% early-payment discount only while open and not overdue.
        disc=round(amt*0.8,2) if status=="open" and days>=0 else amt
        discounted+=disc
        if days<0 and status=="open": warnings.append(f"Overdue: fine {f.get('code','')} was due {f.get('dueDate')} — check the official notice immediately.")
        elif days<=7 and status=="open": warnings.append(f"Deadline close: fine {f.get('code','')} due in {days} days ({f.get('dueDate')}).")
        if status=="appeal": warnings.append(f"Appeal checklist for {f.get('code','')}: notification copy, driver ID, vehicle document, evidence and protocol number.")
        items.append({"name":f"{f.get('code','')} · {f.get('description','fine')}","detail":f"{f.get('severity','')} · {pts} points · R$ {amt:.2f} · due {f.get('dueDate')} ({days} days)","status":status,"value":amt})
    score=max(0,100-points*4)
    return {"count":len(fines),"score":score,"metrics":[{"key":"points","value":points},{"key":"total","value":f"{total:.2f}"},{"key":"discounted","value":f"{discounted:.2f}"}],"items":items,"warnings":warnings}
def demo_data(): return EXAMPLE

def chart_svg(data=None):
    s=analyze(data or demo_data()); items=s["items"]
    mx=max([abs(float(i["value"])) for i in items]+[1]); bars=""
    for i,it in enumerate(items):
        w=max(8,560*abs(float(it["value"]))/mx); y=70+i*64
        label=it["name"][:44].replace("&","&amp;").replace("<","&lt;")
        color="#facc15" if i%2==0 else "#f87171"
        bars+=f'<text x="30" y="{y+22}" fill="#dbeafe" font-size="17">{label}</text><rect x="30" y="{y+30}" width="{w:.1f}" height="18" rx="9" fill="{color}"/><text x="{40+w:.1f}" y="{y+45}" fill="#fff" font-size="16">{it["value"]}</text>\n'
    h=110+len(items)*64
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{h}" viewBox="0 0 760 {h}"><rect width="760" height="{h}" fill="#070b14"/><text x="30" y="42" fill="#fff" font-size="24" font-weight="bold">ARA 1534 — Traffic Fine Guide</text>\n{bars}</svg>\n'
