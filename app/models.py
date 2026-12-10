from sqlalchemy.orm import Mapped, mapped_column
from .database import Base


class Disciplina(Base):
    __tablename__ = "disciplinas"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column()
    nota1: Mapped[float | None] = mapped_column(default=None)
    nota2: Mapped[float | None] = mapped_column(default=None)
    nota3: Mapped[float | None] = mapped_column(default=None)
    faltas: Mapped[int] = mapped_column(default=0)
    total_aulas: Mapped[int] = mapped_column()