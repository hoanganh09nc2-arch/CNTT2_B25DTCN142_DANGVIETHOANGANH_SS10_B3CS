from models import InventoryModel
from schema import InventoryCreate
from sqlalchemy.orm import Session

def create_inventory(inventory: InventoryCreate, db: Session):
    check = db.query(InventoryModel).filter(InventoryModel.warehouse_code == inventory.warehouse_code).first()
    
    if check:
        return None
    
    new_inventory = InventoryModel(
        warehouse_code=inventory.warehouse_code,
        location=inventory.location
    )
    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)

    return new_inventory