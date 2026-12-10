# Controle de Disciplinas

## O problema

O problema é que, um amigo próximo relatou a falta de um site simples que mostrasse a ele as cadeiras que está cursando, bem como sua quantidade de faltas e notas. Um simples rastreador das disciplinas que ele está cursando.

**Recurso principal:** `Disciplina` (nome, três notas, faltas e total de aulas).

## Tecnologias

- **Backend:** Python, FastAPI, Pydantic, SQLAlchemy
- **Banco:** SQLite
- **Frontend:** React (Vite)

## Como rodar

É necessário ter o python e o Node.js instalados.

### Backend

```bash
python -m venv venv
venv\Scripts\activate          # Windows (PowerShell)
pip install -r requirements.txt
uvicorn app.main:app --reload
```

A API sobe em http://localhost:8000 e a documentação em http://localhost:8000/docs.

### Frontend

Em outro terminal:

```bash
cd frontend
npm install
npm run dev
```

Abra http://localhost:5173.

## Como usei IA

Usei o Claude como guia, no qual eu descrevi como queria o funcionamento do projeto e ele sugeriu a estrutura e a ordem de passos. Além de ter auxiliado na criação de código. Acima de tudo, embora ele liderasse a parte estrutural, eu fui o responsável pela modificação dos dados e como eles seriam apresentados na tela do usuário pelo app. Além disso, utilizei o Claude para me fornecer uma lista de possíveis testes para confirmar se tudo estava funcionando e para me ajudar em erros que o código estava apresentando.

## Próximos passos

Penso em melhorar a interface para ficar mais amigável e confortável ao usuário no futuro, e também em adicionar a possibilidade de escolher quantas notas uma cadeira X vai ter, e quanto é necessário para passar na cadeira. Também imagino a possibilidade de uma seção para listar e guardar os conteúdos já vistos e os conteúdos que serão vistos.
