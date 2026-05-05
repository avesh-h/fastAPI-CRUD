from pydantic import BaseModel   # like: import { z } from 'zod'
from sqlalchemy import Column, Integer, String, Float
from database import Base

#   Now here's something important you need to understand first:

#   ▎ You now have two types of models in FastAPI. They do different jobs.

#   ┌──────────────────┬───────────────────────────────────┬───────────────────────┐
#   │                  │          Where it lives           │     What it does      │
#   ├──────────────────┼───────────────────────────────────┼───────────────────────┤
#   │ SQLAlchemy model │ represents a DB table             │ talks to the database │
#   ├──────────────────┼───────────────────────────────────┼───────────────────────┤
#   │ Pydantic model   │ represents request/response shape │ validates API data    │

# So basically there are two types of model one is pydantic model that use to validation your api payload the field you receive from the client.

# and second is the sqlalchemy model that use to talk to the database.

# pydantic model
class Product(BaseModel):        # like: z.object({...})
    id: int
    name: str
    price: float


# sqlalchemy model
class ProductTable(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    price = Column(Float, index=True)