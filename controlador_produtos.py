from fastapi import APIRouter, HTTPException, status
from sqlalchemy import create_engine, text
from produtos import Produto

router = APIRouter(prefix="/produtos", tags=["Produtos"])

DATABASE_URL = "postgresql://postgres:123@localhost:5432/lojinha"


@router.post('/', status_code=status.HTTP_201_CREATED)
def cadastrar(produto: Produto):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = """INSERT INTO produtos (nome_produto, preco, estoque, marca_id)
                     VALUES (:nome, :preco, :estoque, :marca_id)"""
            dados = {"nome": produto.nome, "preco": produto.preco, "estoque": produto.estoque, "marca_id": produto.marca_id}
            con.execute(text(sql), dados)
        return {"mensagem": "Produto cadastrado com sucesso!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


@router.get('/{id}')
def get_one(id: int):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = """SELECT p.id, p.nome_produto, p.preco, p.estoque, p.marca_id, m.nome_marca
                     FROM produtos p
                     LEFT JOIN marcas m ON p.marca_id = m.id
                     WHERE p.id = :id"""
            resultado = con.execute(text(sql), {"id": id}).mappings().one_or_none()
            if resultado is None:
                raise HTTPException(status_code=404, detail="Produto não encontrado")
            return resultado
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


@router.get('/')
def todos():
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = """SELECT p.id, p.nome_produto, p.preco, p.estoque, p.marca_id, m.nome_marca
                     FROM produtos p
                     LEFT JOIN marcas m ON p.marca_id = m.id"""
            resultado = con.execute(text(sql)).mappings().all()
            return resultado
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


@router.put('/{id}')
def atualizar(id: int, produto: Produto):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql_check = "SELECT id FROM produtos WHERE id = :id"
            existe = con.execute(text(sql_check), {"id": id}).fetchone()
            if not existe:
                raise HTTPException(status_code=404, detail="Produto não encontrado para atualização")
            sql_update = "UPDATE produtos SET nome_produto = :nome, preco = :preco, estoque = :estoque, marca_id = :marca_id WHERE id = :id"
            con.execute(text(sql_update), {"id": id, "nome": produto.nome, "preco": produto.preco, "estoque": produto.estoque, "marca_id": produto.marca_id})
        return {"mensagem": f"Produto com ID {id} atualizado com sucesso!"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


@router.delete('/{id}')
def deletar(id: int):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql_check = "SELECT id FROM produtos WHERE id = :id"
            existe = con.execute(text(sql_check), {"id": id}).fetchone()
            if not existe:
                raise HTTPException(status_code=404, detail="Produto não encontrado para exclusão")
            con.execute(text("DELETE FROM produtos WHERE id = :id"), {"id": id})
        return {"mensagem": f"Produto com ID {id} deletado com sucesso!"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()