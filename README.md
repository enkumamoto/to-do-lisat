# To-Do List com FastAPI e HTML

Este é um projeto simples de uma aplicação de Lista de Tarefas (To-Do List) que utiliza FastAPI para o backend e HTML/CSS/JavaScript puros para o frontend.

## Estrutura do Projeto

```
to-do-list/
├── app.py             # Backend da aplicação com FastAPI
├── index.html         # Frontend da aplicação (HTML, CSS e JS)
├── requirements.txt   # Dependências Python do projeto
└── .gitignore         # Arquivos a serem ignorados pelo Git
```

---

## Descrição dos Arquivos

### 📄 `app.py`

Este é o coração da aplicação, o servidor backend construído com o framework **FastAPI**. Suas principais responsabilidades são:

- **Servir o Frontend**: A rota principal (`/`) serve o arquivo `index.html`.
- **API RESTful**: Expõe os endpoints em `/api/tarefas` para realizar as operações de CRUD (Criar, Ler, Atualizar e Deletar) nas tarefas.
- **Armazenamento de Dados**: Utiliza um dicionário em memória (`tarefas_db`) como um banco de dados temporário para armazenar as tarefas. Os dados são perdidos quando o servidor é reiniciado.
- **Validação de Dados**: Usa modelos Pydantic (`Tarefa`, `TarefaCreate`) para garantir que os dados enviados para a API tenham o formato correto.
- **CORS**: Configura o middleware CORS para permitir que o frontend (servido em uma origem diferente durante o desenvolvimento) se comunique com a API sem problemas.

### 📄 `index.html`

Este arquivo contém toda a interface do usuário (frontend). É uma página única (Single Page Application) que inclui:

- **HTML**: A estrutura da página, com um formulário para adicionar novas tarefas e uma lista para exibi-las.
- **CSS**: O estilo visual da aplicação, contido dentro da tag `<style>`, para tornar a interface mais agradável.
- **JavaScript**: A lógica do cliente, contida dentro da tag `<script>`. O JavaScript é responsável por:
  - Buscar e exibir a lista de tarefas ao carregar a página.
  - Enviar os dados do formulário para a API para criar novas tarefas.
  - Enviar requisições para deletar tarefas.
  - Enviar requisições para marcar uma tarefa como concluída (ou não).
  - Exibir mensagens de sucesso e erro para o usuário.

### 📄 `requirements.txt`

Este arquivo lista as bibliotecas Python necessárias para que o projeto funcione.

- `fastapi`: O framework web utilizado para construir a API.
- `uvicorn`: O servidor ASGI (Asynchronous Server Gateway Interface) usado para rodar a aplicação FastAPI.

Para instalar essas dependências, use o comando: `pip install -r requirements.txt`.

---

## Como Executar o Projeto

1.  **Clone o repositório** (se aplicável) e navegue até a pasta do projeto.

2.  **Crie e ative um ambiente virtual** (recomendado):

    ```bash
    python3 -m venv myenv
    source myenv/bin/activate
    ```

3.  **Instale as dependências**:

    ```bash
    pip install -r requirements.txt
    ```

4.  **Inicie o servidor**:

    ```bash
    uvicorn app:app --reload
    ```

    A opção `--reload` faz com que o servidor reinicie automaticamente após qualquer alteração no código.

5.  **Acesse a aplicação**:
    Abra seu navegador e acesse http://127.0.0.1:8000.

6.  **Documentação da API**:
    O FastAPI gera automaticamente uma documentação interativa da API. Você pode acessá-la em http://127.0.0.1:8000/docs.
