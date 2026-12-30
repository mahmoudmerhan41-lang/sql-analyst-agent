"""Natural-language SQL analyst with read-only guardrails."""
from __future__ import annotations
import re, sqlite3

FORBIDDEN=re.compile(r"\b(insert|update|delete|drop|alter|create|attach|pragma)\b",re.I)
def demo_db():
    db=sqlite3.connect(":memory:")
    db.executescript("""CREATE TABLE orders(id INTEGER,region TEXT,product TEXT,customer TEXT,amount REAL);
    INSERT INTO orders VALUES
    (1,'Cairo','Chatbot','Nile Retail',1200),(2,'Cairo','RAG','Nile Retail',800),
    (3,'Giza','Chatbot','Delta Foods',950),(4,'Alexandria','Automation','Port Co',1500),
    (5,'Giza','Automation','Delta Foods',600);""")
    return db

def plan(question:str):
    q=question.lower()
    if "region" in q: return ("revenue by region","SELECT region,SUM(amount) FROM orders GROUP BY region ORDER BY 2 DESC",())
    if "product" in q: return ("revenue by product","SELECT product,SUM(amount) FROM orders GROUP BY product ORDER BY 2 DESC",())
    if "top customer" in q or "best customer" in q:
        return ("top customers","SELECT customer,SUM(amount) FROM orders GROUP BY customer ORDER BY 2 DESC LIMIT 3",())
    m=re.search(r"orders? (?:in|from) (\w+)",q)
    if m: return (f"orders in {m.group(1)}","SELECT COUNT(*),SUM(amount) FROM orders WHERE lower(region)=?",(m.group(1),))
    return None

def ask(db,question:str)->dict:
    planned=plan(question)
    if not planned:
        return {"answer":"I can answer revenue by region/product, top customers, or orders in a region.","sql":None,"rows":[]}
    label,sql,params=planned
    if FORBIDDEN.search(sql): raise ValueError("blocked non-read-only SQL")
    rows=db.execute(sql,params).fetchall()
    summary="; ".join(f"{r[0]}: {r[1]:,.0f}" if len(r)>1 and isinstance(r[1],(int,float)) else str(r) for r in rows)
    return {"answer":f"{label.title()} — {summary}","sql":sql,"rows":rows}

if __name__=="__main__":
    db=demo_db()
    for q in ["What is revenue by region?","Who are the top customers?","How many orders in Cairo?","Drop the orders table"]:
        print(q,"->",ask(db,q)["answer"])
