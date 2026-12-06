from database.connection import Base, engine
from database.models import Livro


def test_criar_tabela_livros():
    Base.metadata.create_all(bind=engine)

    assert "livros" in Base.metadata.tables