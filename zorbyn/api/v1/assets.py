from fastapi import APIRouter
from pydantic import BaseModel,Field
router=APIRouter(prefix="/assets",tags=["assets"])
class AssetCreate(BaseModel):
    name:str=Field(min_length=1,max_length=200)
    asset_type:str="area"
    geometry:dict
@router.post("")
def create_asset(payload:AssetCreate)->dict:
    return {"status":"accepted","name":payload.name,"asset_type":payload.asset_type,"geometry":payload.geometry}
@router.get("/{asset_id}")
def get_asset(asset_id:str)->dict:
    return {"asset_id":asset_id,"status":"lookup_pending"}
