from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.database.connection import Base


class Alerta(Base):
    __tablename__ = "alertas"

    id = Column(Integer, primary_key=True, index=True)

    medicao_id = Column(
        Integer,
        ForeignKey("medicoes.id"),
        nullable=False
    )

    tipo = Column(String(20), nullable=False)
    mensagem = Column(String(255), nullable=False)

    valor = Column(Float, nullable=False)
    limite = Column(Float, nullable=False)

    registrado_em = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
