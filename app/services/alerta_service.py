
from sqlalchemy.orm import Session

from app.models.medicao import Medicao
from app.models.alerta import Alerta


# Limites iniciais de monitoramento
TEMPERATURA_MIN = 10.0
TEMPERATURA_MAX = 35.0

UMIDADE_MIN = 30.0
UMIDADE_MAX = 70.0


def verificar_alertas(medicao: Medicao, db: Session):
    alertas = []

    # Verificação da temperatura
    if medicao.temperatura < TEMPERATURA_MIN:
        alertas.append(
            Alerta(
                medicao_id=medicao.id,
                tipo="temperatura",
                mensagem="Temperatura abaixo do limite mínimo",
                valor=medicao.temperatura,
                limite=TEMPERATURA_MIN
            )
        )

    elif medicao.temperatura > TEMPERATURA_MAX:
        alertas.append(
            Alerta(
                medicao_id=medicao.id,
                tipo="temperatura",
                mensagem="Temperatura acima do limite máximo",
                valor=medicao.temperatura,
                limite=TEMPERATURA_MAX
            )
        )

    # Verificação da umidade
    if medicao.umidade < UMIDADE_MIN:
        alertas.append(
            Alerta(
                medicao_id=medicao.id,
                tipo="umidade",
                mensagem="Umidade abaixo do limite mínimo",
                valor=medicao.umidade,
                limite=UMIDADE_MIN
            )
        )

    elif medicao.umidade > UMIDADE_MAX:
        alertas.append(
            Alerta(
                medicao_id=medicao.id,
                tipo="umidade",
                mensagem="Umidade acima do limite máximo",
                valor=medicao.umidade,
                limite=UMIDADE_MAX
            )
        )

    if alertas:
        db.add_all(alertas)

    return alertas
