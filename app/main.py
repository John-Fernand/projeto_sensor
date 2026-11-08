from fastapi import FastAPI

app = FastAPI(
    title="Sistema de Monitoramento",
    description="API para monitoramento de temperatura e umidade",
    version="1.0.0"
)


@app.get("/")
def inicio():
    return {
        "mensagem": "API funcionando!",
        "projeto": "Monitoramento de temperatura e umidade"
    }


@app.get("/status")
def status():
    return {
        "status": "online"
    }