"""Date-based deadline classification on synthetic input."""
from datetime import date

def pending(tasks, today):
    result=[]
    for title,raw,done in tasks:
        due=date.fromisoformat(raw)
        if not done:result.append((due,title,'Overdue' if due<today else 'Today' if due==today else 'Upcoming'))
    return sorted(result)

if __name__=='__main__':
    sample=[('ML revision','2026-12-08',False),('Lab file','2026-12-06',False),('DSA quiz','2026-12-07',False),('Java practice','2026-12-01',True)]
    today=date(2026,12,7)
    rows=pending(sample,today)
    assert [r[2] for r in rows]==['Overdue','Today','Upcoming']
    for due,title,status in rows:print(due,title,status)
    print('Self-tests passed. Add CSV persistence and editable tasks.')
