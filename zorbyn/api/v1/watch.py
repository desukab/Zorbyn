from fastapi import APIRouter
router=APIRouter(prefix="/watch",tags=["watch"])
@router.get("/{asset_id}")
def watch_asset(asset_id:str)->dict:
    return {"asset_id":asset_id,"status":"ready","signals":[],"events":[],"evidence":[]}
