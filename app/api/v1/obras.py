from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List


from app.db.base import get_db
from app.db.models.obras import Obra
from app.core.security import get_current_user
from app.domain.schemas.obras import ObraCreate, ObraOut, ObraUpdate

router = APIRouter(prefix="/obras", tags=["obras"])

@router.get("", response_model=List[ObraOut])
def list_obras(db: Session = Depends(get_db), _user=Depends(get_current_user)):
    return db.query(Obra).order_by(Obra.id.desc()).all()

@router.post("", response_model=ObraOut, status_code=status.HTTP_201_CREATED)
def create_obra(payload: ObraCreate, db: Session = Depends(get_db), _user=Depends(get_current_user)):
    obra = Obra(**payload.model_dump())
    db.add(obra)
    db.commit()
    db.refresh(obra)
    return obra

@router.get("/{obra_id}", response_model=ObraOut)
def get_obra(obra_id: int, db: Session = Depends(get_db), _user=Depends(get_current_user)):
    obra = db.query(Obra).filter(Obra.id == obra_id).first()
    if not obra:
        raise HTTPException(status_code=404, detail="Obra não encontrada")
    return obra


@router.put("/{obra_id}", response_model=ObraOut)
def update_obra(obra_id: int, payload: ObraUpdate, db: Session = Depends(get_db), _user=Depends(get_current_user)):
    obra = db.query(Obra).filter(Obra.id == obra_id).first()
    if not obra:
        raise HTTPException(status_code=404, detail="Obra não encontrada")

    data = payload.model_dump(exclude_unset=True)
    for k, v in data.items():
        setattr(obra, k, v)

    db.add(obra)
    db.commit()
    db.refresh(obra)
    return obra


@router.delete("/{obra_id}", response_model=dict)
def delete_obra(obra_id: int, db: Session = Depends(get_db), _user=Depends(get_current_user)):
    obra = db.query(Obra).filter(Obra.id == obra_id).first()
    if not obra:
        raise HTTPException(status_code=404, detail="Obra não encontrada")
    db.delete(obra)
    db.commit()
    return {"ok": True}

