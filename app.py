# Importações necessárias do FastAPI e de bibliotecas padrão do Python.
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

# Cria uma instância da aplicação FastAPI.
# O título e a versão serão usados na documentação automática da API (em /docs).
app = FastAPI(title="API de Tarefas", version="1.0.0")

# Configuração do CORS (Cross-Origin Resource Sharing) Middleware.
# Isso permite que o frontend (rodando em uma origem diferente, como file:// ou localhost em outra porta)
# faça requisições para esta API sem ser bloqueado pela política de mesma origem do navegador.
# "allow_origins=["*"]" permite que qualquer origem acesse a API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Monta um diretório para servir arquivos estáticos.
# Neste caso, a rota "/static" servirá arquivos do diretório atual (".").
# Isso não é usado neste exemplo específico, mas é útil se você tiver arquivos CSS ou JS separados.
app.mount("/static", StaticFiles(directory="."), name="static")

# Define a rota principal ("/") da aplicação.
# Quando um usuário acessa a raiz do site, o arquivo 'index.html' é retornado.
@app.get("/")
async def read_index():
    return FileResponse('index.html')

# ... (o resto do seu código dos modelos e rotas da API permanece igual)

# Modelos Pydantic
# Pydantic é usado para validação de dados. Estes modelos definem a estrutura esperada
# dos dados que entram e saem da sua API.

# Modelo base para uma tarefa. Contém os campos comuns.
class TarefaBase(BaseModel):
    titulo: str
    descricao: Optional[str] = None
    concluida: Optional[bool] = False

# Modelo usado para criar uma nova tarefa. Herda de TarefaBase.
# O cliente não precisa enviar o 'id', pois ele é gerado pelo servidor.
class TarefaCreate(TarefaBase):
    pass

# Modelo completo da tarefa, incluindo o 'id'.
# Usado como modelo de resposta para rotas que retornam uma tarefa.
class Tarefa(TarefaBase):
    id: int

    class Config:
        orm_mode = True # Permite que o modelo Pydantic leia dados de objetos (não apenas dicts), útil para ORMs.

# Simulação de um banco de dados em memória usando um dicionário Python.
# Os dados serão perdidos quando o servidor for reiniciado.
tarefas_db = {}
current_id = 2 # Contador para gerar IDs únicos para novas tarefas.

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

# Rota de "boas-vindas" para a API, para verificar se ela está no ar.
@app.get("/api")
def hello():
    return {"mensagem": "Bem-vindo à API de Lista de Tarefas!"}

# Rota para listar todas as tarefas.
# 'response_model=List[Tarefa]' garante que a resposta será uma lista de objetos Tarefa.
@app.get("/api/tarefas", response_model=List[Tarefa])
def listar_tarefas():
    return list(tarefas_db.values())

# Rota para criar uma nova tarefa.
# Recebe um objeto 'TarefaCreate' no corpo da requisição (body).
# 'status_code=status.HTTP_201_CREATED' define o código de status HTTP para sucesso na criação.
@app.post("/api/tarefas", response_model=Tarefa, status_code=status.HTTP_201_CREATED)
def criar_tarefa(tarefa: TarefaCreate):
    global current_id # Usa a variável global para o contador de ID.
    current_id += 1
    
    # Cria um dicionário para a nova tarefa com os dados recebidos.
    nova_tarefa = {
        "id": current_id,
        "titulo": tarefa.titulo,
        "descricao": tarefa.descricao,
        "concluida": tarefa.concluida
    }
    
    # Adiciona a nova tarefa ao nosso "banco de dados".
    tarefas_db[current_id] = nova_tarefa
    return nova_tarefa

# Rota para atualizar uma tarefa existente.
# Usa um 'path parameter' ({tarefa_id}) para identificar a tarefa.
# Recebe os dados atualizados no corpo da requisição.
@app.put("/api/tarefas/{tarefa_id}", response_model=Tarefa)
def atualizar_tarefa(tarefa_id: int, tarefa: TarefaCreate):
    # Verifica se a tarefa existe. Se não, lança uma exceção HTTP 404 (Not Found).
    if tarefa_id not in tarefas_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada"
        )
    # Atualiza os dados da tarefa no "banco de dados".
    tarefas_db[tarefa_id].update({
        "titulo": tarefa.titulo,
        "descricao": tarefa.descricao,
        "concluida": tarefa.concluida
    })
    
    return tarefas_db[tarefa_id]

# Rota para obter uma única tarefa pelo seu ID.
@app.get("/api/tarefas/{tarefa_id}", response_model=Tarefa)
def obter_tarefa(tarefa_id: int):
    # Verifica se a tarefa existe.
    if tarefa_id not in tarefas_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada"
        )
    return tarefas_db[tarefa_id]

# Rota para deletar uma tarefa.
@app.delete("/api/tarefas/{tarefa_id}")
def deletar_tarefa(tarefa_id: int):
    # Verifica se a tarefa existe.
    if tarefa_id not in tarefas_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada"
        )
    
    # Remove a tarefa do "banco de dados".
    del tarefas_db[tarefa_id]
    return {"mensagem": "Tarefa deletada com sucesso"}

# Bloco de execução principal.
# Este código só será executado se o script 'app.py' for chamado diretamente.
# Inicia o servidor Uvicorn, que é um servidor ASGI necessário para rodar o FastAPI.
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
