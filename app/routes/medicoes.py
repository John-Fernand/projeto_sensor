
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.medicao import Medicao
from app.schemas.medicao import MedicaoCreate, MedicaoResponse
from app.services.alerta_service import verificar_alertas

router = APIRouter(prefix="/medicoes", tags=["Medições"])


@router.post("/", response_model=MedicaoResponse)
def criar_medicao(
    dados: MedicaoCreate,
    db: Session = Depends(get_db)
):
    nova_medicao = Medicao(
        temperatura=dados.temperatura,
        umidade=dados.umidade,
        dispositivo_id=dados.dispositivo_id
    )

    db.add(nova_medicao)
    db.flush()

    verificar_alertas(nova_medicao, db)

    db.commit()
    db.refresh(nova_medicao)

    return nova_medicao


@router.get("/", response_model=list[MedicaoResponse])
def listar_medicoes(db: Session = Depends(get_db)):
    return (
        db.query(Medicao)
        .order_by(Medicao.registrado_em.desc())
        .all()
    )

