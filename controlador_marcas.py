from fastapi import APIRouter, HTTPException, status
from sqlalchemy import create_engine, text
from marcas import Marca

router = APIRouter(prefix="/marcas", tags=["Marcas"])

DATABASE_URL = "postgresql://postgres:123@localhost:5432/lojinha"


@router.post('/', status_code=status.HTTP_201_CREATED)
def cadastrar(marca: Marca):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = """INSERT INTO marcas (nome_marca, pais_origem)
                     VALUES (:nome, :pais)"""
            dados = {"nome": marca.nome, "pais": marca.pais_origem}
            con.execute(text(sql), dados)
        return {"mensagem": "Marca cadastrada com sucesso!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


@router.get('/{id}')
def get_one(id: int):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = "SELECT id, nome_marca, pais_origem FROM marcas WHERE id = :id"
            resultado = con.execute(text(sql), {"id": id}).mappings().one_or_none()
            if resultado is None:
                raise HTTPException(status_code=404, detail="Marca não encontrada")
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
            sql = "SELECT id, nome_marca, pais_origem FROM marcas"
            resultado = con.execute(text(sql)).mappings().all()
            return resultado
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


@router.put('/{id}')
def atualizar(id: int, marca: Marca):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql_check = "SELECT id FROM marcas WHERE id = :id"
            existe = con.execute(text(sql_check), {"id": id}).fetchone()
            if not existe:
                raise HTTPException(status_code=404, detail="Marca não encontrada para atualização")
            sql_update = "UPDATE marcas SET nome_marca = :nome, pais_origem = :pais WHERE id = :id"
            con.execute(text(sql_update), {"id": id, "nome": marca.nome, "pais": marca.pais_origem})
        return {"mensagem": f"Marca com ID {id} atualizada com sucesso!"}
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
            sql_check = "SELECT id FROM marcas WHERE id = :id"
            existe = con.execute(text(sql_check), {"id": id}).fetchone()
            if not existe:
                raise HTTPException(status_code=404, detail="Marca não encontrada para exclusão")
            con.execute(text("DELETE FROM marcas WHERE id = :id"), {"id": id})
        return {"mensagem": f"Marca com ID {id} deletada com sucesso!"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()