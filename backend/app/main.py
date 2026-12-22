import os, secrets, hashlib, hmac, json, urllib.request, urllib.error
from datetime import datetime, timedelta, timezone
from typing import Optional
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import create_engine, String, Integer, Float, DateTime, ForeignKey, Text, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker, Session

DATABASE_URL=os.getenv("DATABASE_URL","sqlite:///./smartbiz.db")
engine=create_engine(DATABASE_URL,connect_args={"check_same_thread":False} if DATABASE_URL.startswith("sqlite") else {},pool_pre_ping=True)
SessionLocal=sessionmaker(bind=engine,autoflush=False,autocommit=False)
SECRET=os.getenv("JWT_SECRET","CHANGE-ME-BEFORE-DEPLOYMENT-"+secrets.token_hex(24))
ALGORITHM="HS256"
class Base(DeclarativeBase): pass
class Business(Base):
 __tablename__="businesses"
 id:Mapped[int]=mapped_column(primary_key=True); name:Mapped[str]=mapped_column(String(180))
 created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
class User(Base):
 __tablename__="users"
 id:Mapped[int]=mapped_column(primary_key=True); business_id:Mapped[int]=mapped_column(ForeignKey("businesses.id")); name:Mapped[str]=mapped_column(String(160)); email:Mapped[str]=mapped_column(String(255),unique=True,index=True); password_hash:Mapped[str]=mapped_column(String(300)); created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
class Product(Base):
 __tablename__="products"
 id:Mapped[int]=mapped_column(primary_key=True); business_id:Mapped[int]=mapped_column(index=True); name:Mapped[str]=mapped_column(String(180)); category:Mapped[str]=mapped_column(String(100),default="General"); sku:Mapped[str]=mapped_column(String(80),default=""); quantity:Mapped[int]=mapped_column(Integer,default=0); reorder_level:Mapped[int]=mapped_column(Integer,default=5); unit_price:Mapped[float]=mapped_column(Float,default=0); created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
class Customer(Base):
 __tablename__="customers"
 id:Mapped[int]=mapped_column(primary_key=True); business_id:Mapped[int]=mapped_column(index=True); name:Mapped[str]=mapped_column(String(180)); email:Mapped[str]=mapped_column(String(255),default=""); phone:Mapped[str]=mapped_column(String(50),default=""); created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
class Supplier(Base):
 __tablename__="suppliers"
 id:Mapped[int]=mapped_column(primary_key=True); business_id:Mapped[int]=mapped_column(index=True); name:Mapped[str]=mapped_column(String(180)); contact:Mapped[str]=mapped_column(String(120),default=""); phone:Mapped[str]=mapped_column(String(50),default=""); email:Mapped[str]=mapped_column(String(255),default="")
class Employee(Base):
 __tablename__="employees"
 id:Mapped[int]=mapped_column(primary_key=True); business_id:Mapped[int]=mapped_column(index=True); name:Mapped[str]=mapped_column(String(180)); role:Mapped[str]=mapped_column(String(100),default="Staff"); email:Mapped[str]=mapped_column(String(255),default=""); salary:Mapped[float]=mapped_column(Float,default=0)
class Sale(Base):
 __tablename__="sales"
 id:Mapped[int]=mapped_column(primary_key=True); business_id:Mapped[int]=mapped_column(index=True); customer_id:Mapped[Optional[int]]=mapped_column(Integer,nullable=True); customer_name:Mapped[str]=mapped_column(String(180)); total:Mapped[float]=mapped_column(Float); status:Mapped[str]=mapped_column(String(30),default="Processing"); notes:Mapped[str]=mapped_column(Text,default=""); created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
class SaleItem(Base):
 __tablename__="sale_items"
 id:Mapped[int]=mapped_column(primary_key=True); sale_id:Mapped[int]=mapped_column(ForeignKey("sales.id",ondelete="CASCADE")); product_id:Mapped[int]=mapped_column(Integer); product_name:Mapped[str]=mapped_column(String(180)); quantity:Mapped[int]=mapped_column(Integer); unit_price:Mapped[float]=mapped_column(Float)
class Expense(Base):
 __tablename__="expenses"
 id:Mapped[int]=mapped_column(primary_key=True); business_id:Mapped[int]=mapped_column(index=True); title:Mapped[str]=mapped_column(String(180)); category:Mapped[str]=mapped_column(String(100),default="General"); amount:Mapped[float]=mapped_column(Float); date:Mapped[str]=mapped_column(String(30),default="")

Base.metadata.create_all(engine)
app=FastAPI(title="SmartBiz AI API",version="2.0.0")
origins=os.getenv("CORS_ORIGINS","http://localhost:3000").split(",")
app.add_middleware(CORSMiddleware,allow_origins=origins,allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
def db():
 s=SessionLocal()
 try: yield s
 finally: s.close()
def hash_password(password:str):
 salt=secrets.token_bytes(16); dk=hashlib.pbkdf2_hmac("sha256",password.encode(),salt,310000)
 return salt.hex()+":"+dk.hex()
def verify_password(password:str,stored:str):
 try:
  salt,expected=stored.split(":"); actual=hashlib.pbkdf2_hmac("sha256",password.encode(),bytes.fromhex(salt),310000).hex()
  return hmac.compare_digest(actual,expected)
 except Exception:return False
def token_for(user:User):
 return jwt.encode({"sub":str(user.id),"business_id":user.business_id,"exp":datetime.now(timezone.utc)+timedelta(days=7)},SECRET,algorithm=ALGORITHM)
bearer=HTTPBearer(auto_error=False)
def current_user(creds:HTTPAuthorizationCredentials=Depends(bearer),s:Session=Depends(db)):
 # Temporary no-login demo mode requested for the current build.
 # Only synthetic demo records should be stored in this shared workspace.
 if not creds:
  user=s.query(User).filter_by(email="demo@smartbiz.local").first()
  if user: return user
  business=Business(name="SmartBiz Demo Business")
  s.add(business); s.flush()
  user=User(business_id=business.id,name="Demo Manager",email="demo@smartbiz.local",password_hash=hash_password(secrets.token_urlsafe(24)))
  s.add(user); s.commit(); s.refresh(user)
  return user
 try: payload=jwt.decode(creds.credentials,SECRET,algorithms=[ALGORITHM]); uid=int(payload["sub"])
 except (JWTError,ValueError,KeyError): raise HTTPException(401,"Session expired; sign in again")
 user=s.get(User,uid)
 if not user: raise HTTPException(401,"Account not found")
 return user
def biz(user:User): return user.business_id
class Register(BaseModel):
 name:str=Field(min_length=2,max_length=160); business_name:str=Field(min_length=2,max_length=180); email:str; password:str=Field(min_length=8,max_length=128)
class Login(BaseModel): email:str; password:str
class ProductIn(BaseModel):
 name:str=Field(min_length=1,max_length=180); category:str="General"; sku:str=""; quantity:int=Field(ge=0); reorder_level:int=Field(default=5,ge=0); unit_price:float=Field(ge=0)
class CustomerIn(BaseModel): name:str=Field(min_length=1,max_length=180); email:str=""; phone:str=""
class SupplierIn(BaseModel): name:str=Field(min_length=1,max_length=180); contact:str=""; phone:str=""; email:str=""
class EmployeeIn(BaseModel): name:str=Field(min_length=1,max_length=180); role:str="Staff"; email:str=""; salary:float=Field(default=0,ge=0)
class ExpenseIn(BaseModel): title:str=Field(min_length=1,max_length=180); category:str="General"; amount:float=Field(gt=0); date:str=""
class ItemIn(BaseModel): product_id:int; quantity:int=Field(gt=0)
class SaleIn(BaseModel): customer_name:str=Field(min_length=1,max_length=180); items:list[ItemIn]=Field(min_length=1); notes:str=""
def dump(x): return {k:v for k,v in x.__dict__.items() if not k.startswith("_")}
@app.get("/")
def health(): return {"ok":True,"app":"SmartBiz AI API","status":"ready"}
@app.get("/api/v1/health")
def health_v1(s:Session=Depends(db)):
 try:s.execute(func.count(User.id).select()); return {"ok":True,"database":"connected"}
 except Exception as e: raise HTTPException(503,"Database unavailable")
@app.post("/register", include_in_schema=False)
@app.post("/api/v1/auth/register")
def register(data:Register,s:Session=Depends(db)):
 email=data.email.strip().lower()
 if s.query(User).filter_by(email=email).first(): raise HTTPException(409,"Email already registered")
 business=Business(name=data.business_name.strip()); s.add(business); s.flush()
 user=User(business_id=business.id,name=data.name.strip(),email=email,password_hash=hash_password(data.password)); s.add(user); s.commit(); s.refresh(user)
 return {"token":token_for(user),"user":{"name":user.name,"email":user.email,"business_name":business.name}}
@app.post("/login", include_in_schema=False)
@app.post("/api/v1/auth/login")
def login(data:Login,s:Session=Depends(db)):
 user=s.query(User).filter_by(email=data.email.strip().lower()).first()
 if not user or not verify_password(data.password,user.password_hash): raise HTTPException(401,"Email or password is incorrect")
 b=s.get(Business,user.business_id)
 return {"token":token_for(user),"user":{"name":user.name,"email":user.email,"business_name":b.name if b else "Business"}}
@app.get("/api/v1/auth/me")
def me(u:User=Depends(current_user),s:Session=Depends(db)):
 b=s.get(Business,u.business_id); return {"name":u.name,"email":u.email,"business_name":b.name if b else "Business"}
@app.get("/data", include_in_schema=False)
@app.get("/api/v1/dashboard")
def dashboard(u:User=Depends(current_user),s:Session=Depends(db)):
 bid=biz(u); products=s.query(Product).filter_by(business_id=bid).all(); sales=s.query(Sale).filter_by(business_id=bid).all(); expenses=s.query(Expense).filter_by(business_id=bid).all()
 revenue=sum(x.total for x in sales if x.status.lower()!="refunded"); costs=sum(x.amount for x in expenses)
 return {"revenue":revenue,"expenses":costs,"profit":revenue-costs,"orders":len(sales),"customers":s.query(Customer).filter_by(business_id=bid).count(),"products":len(products),"low_stock":[dump(p) for p in products if p.quantity<=p.reorder_level],"recent_sales":[dump(x) for x in sorted(sales,key=lambda z:z.created_at,reverse=True)[:8]]}
def crud_routes(model, schema, prefix):
 def list_items(u,s): return [dump(x) for x in s.query(model).filter_by(business_id=biz(u)).order_by(model.id.desc()).all()]
 def create_item(data,u,s):
  obj=model(business_id=biz(u),**data.model_dump()); s.add(obj); s.commit(); s.refresh(obj); return dump(obj)
 def delete_item(item_id,u,s):
  obj=s.query(model).filter_by(id=item_id,business_id=biz(u)).first()
  if not obj: raise HTTPException(404,"Record not found")
  s.delete(obj); s.commit(); return {"ok":True}
 app.add_api_route(prefix,list_items,methods=["GET"],name=prefix+"_list")
 app.add_api_route(prefix,create_item,methods=["POST"],name=prefix+"_create")
 app.add_api_route(prefix+"/{item_id}",delete_item,methods=["DELETE"],name=prefix+"_delete")
 # Dependencies are attached through explicit signature wrappers below.
 return
# Explicit endpoint signatures keep OpenAPI schemas and tenant checks clear.
@app.get("/products", include_in_schema=False)
@app.get("/api/v1/products")
def products(u:User=Depends(current_user),s:Session=Depends(db)): return [dump(x) for x in s.query(Product).filter_by(business_id=biz(u)).order_by(Product.id.desc()).all()]
@app.post("/products", include_in_schema=False)
@app.post("/api/v1/products")
def add_product(d:ProductIn,u:User=Depends(current_user),s:Session=Depends(db)):
 x=Product(business_id=biz(u),**d.model_dump());s.add(x);s.commit();s.refresh(x);return dump(x)
@app.delete("/products/{i}", include_in_schema=False)
@app.delete("/api/v1/products/{i}")
def del_product(i:int,u:User=Depends(current_user),s:Session=Depends(db)):
 x=s.query(Product).filter_by(id=i,business_id=biz(u)).first()
 if not x:raise HTTPException(404,"Product not found")
 s.delete(x);s.commit();return {"ok":True}
@app.get("/customers", include_in_schema=False)
@app.get("/api/v1/customers")
def customers(u:User=Depends(current_user),s:Session=Depends(db)):return [dump(x) for x in s.query(Customer).filter_by(business_id=biz(u)).order_by(Customer.id.desc()).all()]
@app.post("/customers", include_in_schema=False)
@app.post("/api/v1/customers")
def add_customer(d:CustomerIn,u:User=Depends(current_user),s:Session=Depends(db)):
 x=Customer(business_id=biz(u),**d.model_dump());s.add(x);s.commit();s.refresh(x);return dump(x)
@app.delete("/customers/{i}", include_in_schema=False)
@app.delete("/api/v1/customers/{i}")
def del_customer(i:int,u:User=Depends(current_user),s:Session=Depends(db)):
 x=s.query(Customer).filter_by(id=i,business_id=biz(u)).first()
 if not x:raise HTTPException(404,"Customer not found")
 s.delete(x);s.commit();return {"ok":True}
@app.get("/suppliers", include_in_schema=False)
@app.get("/api/v1/suppliers")
def suppliers(u:User=Depends(current_user),s:Session=Depends(db)):return [dump(x) for x in s.query(Supplier).filter_by(business_id=biz(u)).all()]
@app.post("/suppliers", include_in_schema=False)
@app.post("/api/v1/suppliers")
def add_supplier(d:SupplierIn,u:User=Depends(current_user),s:Session=Depends(db)):
 x=Supplier(business_id=biz(u),**d.model_dump());s.add(x);s.commit();s.refresh(x);return dump(x)
@app.delete("/suppliers/{i}", include_in_schema=False)
@app.delete("/api/v1/suppliers/{i}")
def del_supplier(i:int,u:User=Depends(current_user),s:Session=Depends(db)):
 x=s.query(Supplier).filter_by(id=i,business_id=biz(u)).first()
 if not x:raise HTTPException(404,"Supplier not found")
 s.delete(x);s.commit();return {"ok":True}
@app.get("/employees", include_in_schema=False)
@app.get("/api/v1/employees")
def employees(u:User=Depends(current_user),s:Session=Depends(db)):return [dump(x) for x in s.query(Employee).filter_by(business_id=biz(u)).all()]
@app.post("/employees", include_in_schema=False)
@app.post("/api/v1/employees")
def add_employee(d:EmployeeIn,u:User=Depends(current_user),s:Session=Depends(db)):
 x=Employee(business_id=biz(u),**d.model_dump());s.add(x);s.commit();s.refresh(x);return dump(x)
@app.delete("/employees/{i}", include_in_schema=False)
@app.delete("/api/v1/employees/{i}")
def del_employee(i:int,u:User=Depends(current_user),s:Session=Depends(db)):
 x=s.query(Employee).filter_by(id=i,business_id=biz(u)).first()
 if not x:raise HTTPException(404,"Employee not found")
 s.delete(x);s.commit();return {"ok":True}
@app.get("/expenses", include_in_schema=False)
@app.get("/api/v1/expenses")
def expenses(u:User=Depends(current_user),s:Session=Depends(db)):return [dump(x) for x in s.query(Expense).filter_by(business_id=biz(u)).order_by(Expense.id.desc()).all()]
@app.post("/expenses", include_in_schema=False)
@app.post("/api/v1/expenses")
def add_expense(d:ExpenseIn,u:User=Depends(current_user),s:Session=Depends(db)):
 x=Expense(business_id=biz(u),**d.model_dump());s.add(x);s.commit();s.refresh(x);return dump(x)
@app.delete("/expenses/{i}", include_in_schema=False)
@app.delete("/api/v1/expenses/{i}")
def del_expense(i:int,u:User=Depends(current_user),s:Session=Depends(db)):
 x=s.query(Expense).filter_by(id=i,business_id=biz(u)).first()
 if not x:raise HTTPException(404,"Expense not found")
 s.delete(x);s.commit();return {"ok":True}
@app.get("/sales", include_in_schema=False)
@app.get("/api/v1/sales")
def sales(u:User=Depends(current_user),s:Session=Depends(db)):return [dump(x) for x in s.query(Sale).filter_by(business_id=biz(u)).order_by(Sale.id.desc()).all()]
@app.post("/sales", include_in_schema=False)
@app.post("/api/v1/sales")
def add_sale(d:SaleIn,u:User=Depends(current_user),s:Session=Depends(db)):
 try:
  total=0; lines=[]
  for item in d.items:
   p=s.query(Product).filter_by(id=item.product_id,business_id=biz(u)).with_for_update().first()
   if not p: raise HTTPException(404,"Selected product not found")
   if p.quantity<item.quantity: raise HTTPException(400,f"Not enough stock for {p.name}")
   total+=p.unit_price*item.quantity; lines.append((p,item.quantity))
  sale=Sale(business_id=biz(u),customer_name=d.customer_name.strip(),total=total,notes=d.notes,status="Processing")
  s.add(sale);s.flush()
  for p,q in lines:
   p.quantity-=q;s.add(SaleItem(sale_id=sale.id,product_id=p.id,product_name=p.name,quantity=q,unit_price=p.unit_price))
  s.commit();s.refresh(sale);return dump(sale)
 except Exception:
  s.rollback();raise
@app.patch("/sales/{i}/status", include_in_schema=False)
@app.patch("/api/v1/sales/{i}/status")
def sale_status(i:int,status:str,u:User=Depends(current_user),s:Session=Depends(db)):
 if status not in ["Processing","Pending","Delivered","Cancelled","Refunded"]:raise HTTPException(400,"Invalid status")
 x=s.query(Sale).filter_by(id=i,business_id=biz(u)).first()
 if not x:raise HTTPException(404,"Order not found")
 if x.status not in ["Cancelled","Refunded"] and status in ["Cancelled","Refunded"]:
  for line in s.query(SaleItem).filter_by(sale_id=x.id).all():
   p=s.query(Product).filter_by(id=line.product_id,business_id=biz(u)).first()
   if p:p.quantity+=line.quantity
 x.status=status;s.commit();return dump(x)


# Smart intelligence: Gemini assistant (optional API key), sales forecasting and operational alerts.
class ChatIn(BaseModel):
 message: str = Field(min_length=1, max_length=4000)

@app.post("/api/v1/ai/chat")
def ai_chat(data: ChatIn, u: User = Depends(current_user), s: Session = Depends(db)):
 bid = biz(u)
 sales = s.query(Sale).filter_by(business_id=bid).all()
 products = s.query(Product).filter_by(business_id=bid).all()
 expenses = s.query(Expense).filter_by(business_id=bid).all()
 context = {
  "business": s.get(Business, bid).name if s.get(Business, bid) else "Business",
  "revenue": round(sum(x.total for x in sales if x.status.lower() not in ["refunded", "cancelled"]), 2),
  "expenses": round(sum(x.amount for x in expenses), 2),
  "orders": len(sales),
  "products": [{"name":x.name,"stock":x.quantity,"price":x.unit_price} for x in products[:40]],
  "low_stock": [x.name for x in products if x.quantity <= x.reorder_level]
 }
 key = os.getenv("GEMINI_API_KEY", "").strip()
 if key:
  prompt = ("You are SmartBiz AI, a practical small-business operations assistant. "
            "Use only the business data supplied; clearly label assumptions. "
            "Give concise, actionable answers. Business data: " + json.dumps(context) +
            "\\nUser question: " + data.message)
  payload = json.dumps({"contents":[{"parts":[{"text":prompt}]}]}).encode()
  req = urllib.request.Request(
   "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key="+key,
   data=payload, headers={"Content-Type":"application/json"}, method="POST")
  try:
   with urllib.request.urlopen(req, timeout=25) as response:
    result=json.loads(response.read().decode())
   answer=result["candidates"][0]["content"]["parts"][0]["text"]
   return {"answer":answer,"provider":"Gemini"}
  except Exception:
   pass
 q=data.message.lower()
 if any(k in q for k in ["stock","inventory","reorder"]):
  answer=("Low-stock products: "+(", ".join(context["low_stock"]) if context["low_stock"] else "none")+
          ". Review the Inventory page and restock products at or below their reorder level.")
 elif any(k in q for k in ["profit","revenue","sale","sales","income"]):
  answer=f"Your recorded revenue is Rs {context['revenue']:,.2f}, expenses are Rs {context['expenses']:,.2f}, and estimated net result is Rs {context['revenue']-context['expenses']:,.2f} across {context['orders']} orders."
 else:
  answer=f"I can help with your saved business figures. You have {context['orders']} orders, {len(context['products'])} products and {len(context['low_stock'])} low-stock alerts. Ask me about sales, profit, inventory or next steps. Add GEMINI_API_KEY to backend settings for Gemini-powered answers."
 return {"answer":answer,"provider":"SmartBiz rules (add GEMINI_API_KEY for Gemini)"}

@app.get("/api/v1/analytics/forecast")
def sales_forecast(u: User = Depends(current_user), s: Session = Depends(db)):
 bid=biz(u)
 sales=s.query(Sale).filter_by(business_id=bid).filter(Sale.status.notin_(["Cancelled","Refunded"])).all()
 now=datetime.utcnow()
 buckets={}
 for sale in sales:
  key=sale.created_at.strftime("%Y-%m")
  buckets[key]=buckets.get(key,0)+sale.total
 labels=sorted(buckets.keys())[-6:]
 values=[round(buckets[k],2) for k in labels]
 recent=values[-3:] or [0]
 avg=sum(recent)/len(recent)
 forecast=[round(avg,2) for _ in range(3)]
 next_month=(now.replace(day=1)+timedelta(days=32)).replace(day=1)
 future=[(next_month+timedelta(days=32*i)).strftime("%Y-%m") for i in range(3)]
 return {"history":[{"month":k,"revenue":v} for k,v in zip(labels,values)],
         "forecast":[{"month":k,"revenue":v} for k,v in zip(future,forecast)],
         "method":"3-month moving average","note":"Forecast is an estimate based on recorded sales, not a guarantee."}

@app.get("/api/v1/automations/alerts")
def automation_alerts(u: User = Depends(current_user), s: Session = Depends(db)):
 bid=biz(u)
 low=s.query(Product).filter(Product.business_id==bid,Product.quantity<=Product.reorder_level).all()
 pending=s.query(Sale).filter(Sale.business_id==bid,Sale.status.in_(["Pending","Processing"])).order_by(Sale.created_at.desc()).all()
 alerts=[]
 for p in low:
  alerts.append({"type":"low_stock","severity":"warning","title":"Restock "+p.name,
                 "detail":f"Only {p.quantity} units remain; reorder threshold is {p.reorder_level}.",
                 "record_id":p.id})
 for order in pending:
  alerts.append({"type":"order_followup","severity":"info","title":f"Follow up order #{order.id}",
                 "detail":f"{order.customer_name} · Rs {order.total:,.2f} · status {order.status}.",
                 "record_id":order.id})
 return {"alerts":alerts,"count":len(alerts),
         "rules":["Low-stock threshold monitoring","Pending/processing order follow-up"]}
