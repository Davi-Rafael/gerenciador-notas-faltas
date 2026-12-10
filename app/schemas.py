from pydantic import BaseModel, Field, ConfigDict


class DisciplinaCreate(BaseModel):
    nome: str = Field(min_length=1, max_length=100)
    nota1: float | None = Field(default=None, ge=0, le=10)
    nota2: float | None = Field(default=None, ge=0, le=10)
    nota3: float | None = Field(default=None, ge=0, le=10)
    faltas: int = Field(default=0, ge=0)
    total_aulas: int = Field(gt=0)


class DisciplinaOut(DisciplinaCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int