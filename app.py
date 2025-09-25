from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles  # Adicione esta importação
from fastapi.responses import FileResponse  # Adicione esta importação
import os

app = FastAPI(title="API de Tarefas", version="1.0.0")

# Configuração CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir arquivos estáticos (HTML, CSS, JS)
app.mount("/static", StaticFiles(directory="."), name="static")

# Rota para servir a página HTML principal
@app.get("/")
async def read_index():
    return FileResponse('index.html')

# ... (o resto do seu código dos modelos e rotas da API permanece igual)

# Modelos Pydantic
class TarefaBase(BaseModel):
    titulo: str
    descricao: Optional[str] = None
    concluida: Optional[bool] = False

class TarefaCreate(TarefaBase):
    pass

class Tarefa(TarefaBase):
    id: int

    class Config:
        orm_mode = True

# Dados em memória
tarefas_db = {}
current_id = 2

# Dados iniciais
tarefas_db[1] = {
    "id": 1,
    "titulo": "Estudar Python",
    "descricao": "Praticar desenvolvimento de APIs com FastAPI",
    "concluida": False
}

tarefas_db[2] = {
    "id": 2,
    "titulo": "Fazer compras",
    "descricao": "Comprar ingredientes para o jantar",
    "concluida": False
}

# Rotas da API (mantidas iguais)
@app.get("/api")
def hello():
    return {"mensagem": "Bem-vindo à API de Lista de Tarefas!"}

@app.get("/api/tarefas", response_model=List[Tarefa])
def listar_tarefas():
    return list(tarefas_db.values())

@app.post("/api/tarefas", response_model=Tarefa, status_code=status.HTTP_201_CREATED)
def criar_tarefa(tarefa: TarefaCreate):
    global current_id
    current_id += 1
    
    nova_tarefa = {
        "id": current_id,
        "titulo": tarefa.titulo,
        "descricao": tarefa.descricao,
        "concluida": tarefa.concluida
    }
    
    tarefas_db[current_id] = nova_tarefa
    return nova_tarefa

@app.put("/api/tarefas/{tarefa_id}", response_model=Tarefa)
def atualizar_tarefa(tarefa_id: int, tarefa: TarefaCreate):
    if tarefa_id not in tarefas_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada"
        )
    
    tarefas_db[tarefa_id].update({
        "titulo": tarefa.titulo,
        "descricao": tarefa.descricao,
        "concluida": tarefa.concluida
    })
    
    return tarefas_db[tarefa_id]

@app.get("/api/tarefas/{tarefa_id}", response_model=Tarefa)
def obter_tarefa(tarefa_id: int):
    if tarefa_id not in tarefas_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada"
        )
    return tarefas_db[tarefa_id]

@app.delete("/api/tarefas/{tarefa_id}")
def deletar_tarefa(tarefa_id: int):
    if tarefa_id not in tarefas_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada"
        )
    
    del tarefas_db[tarefa_id]
    return {"mensagem": "Tarefa deletada com sucesso"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)