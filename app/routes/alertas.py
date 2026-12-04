
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.alerta import Alerta
from app.schemas.alerta import AlertaResponse

router = APIRouter(prefix="/alertas", tags=["Alertas"])


@router.get("/", response_model=list[AlertaResponse])
def listar_alertas(db: Session = Depends(get_db)):
    return (
        db.query(Alerta)
        .order_by(Alerta.registrado_em.desc())
        .all()
    )
