from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from . import models, schemas
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Controle de Disciplinas")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/disciplinas", response_model=list[schemas.DisciplinaOut])
def listar(db: Session = Depends(get_db)):
    return db.query(models.Disciplina).all()


@app.get("/disciplinas/{disciplina_id}", response_model=schemas.DisciplinaOut)
def buscar(disciplina_id: int, db: Session = Depends(get_db)):
    d = db.get(models.Disciplina, disciplina_id)
    if d is None:
        raise HTTPException(status_code=404, detail="Disciplina não encontrada")
    return d


@app.post("/disciplinas", response_model=schemas.DisciplinaOut, status_code=201)
def criar(dados: schemas.DisciplinaCreate, db: Session = Depends(get_db)):
    d = models.Disciplina(**dados.model_dump())
    db.add(d)
    db.commit()
    db.refresh(d)
    return d


@app.put("/disciplinas/{disciplina_id}", response_model=schemas.DisciplinaOut)
def editar(disciplina_id: int, dados: schemas.DisciplinaCreate, db: Session = Depends(get_db)):
    d = db.get(models.Disciplina, disciplina_id)
    if d is None:
        raise HTTPException(status_code=404, detail="Disciplina não encontrada")
    for campo, valor in dados.model_dump().items():
        setattr(d, campo, valor)
    db.commit()
    db.refresh(d)
    return d


@app.delete("/disciplinas/{disciplina_id}", status_code=204)
def apagar(disciplina_id: int, db: Session = Depends(get_db)):
    d = db.get(models.Disciplina, disciplina_id)
    if d is None:
        raise HTTPException(status_code=404, detail="Disciplina não encontrada")
    db.delete(d)
    db.commit()