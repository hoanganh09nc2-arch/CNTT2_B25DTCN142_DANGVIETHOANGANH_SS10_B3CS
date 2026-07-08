from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session

from database import *
from models import *
from schema import *
from user_service import *

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/inventories", response_model=InventoryCreate, status_code=status.HTTP_201_CREATED)
def add_inventory(inventory: InventoryCreate, db: Session = Depends(get_db)):
    check = create_inventory(inventory, db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )
    return check