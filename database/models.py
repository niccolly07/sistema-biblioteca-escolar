from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from database.connection import Base


class Livro(Base):
    __tablename__ = "livros"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    titulo: Mapped[str] = mapped_column(String(255), nullable=False)
    autor: Mapped[str] = mapped_column(String(255), nullable=False)
    ano_publicacao: Mapped[int] = mapped_column(Integer, nullable=False)