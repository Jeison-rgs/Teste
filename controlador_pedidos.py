from fastapi import APIRouter, HTTPException, status
from sqlalchemy import create_engine, text
from pedidos import Pedido

router = APIRouter(prefix="/pedidos", tags=["Pedidos"])

DATABASE_URL = "postgresql://postgres:123@localhost:5432/lojinha"


@router.post('/', status_code=status.HTTP_201_CREATED)
def cadastrar(pedido: Pedido):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = "INSERT INTO pedidos (cliente_id, data_pedido, status) VALUES (:cliente_id, :data_pedido, :status)"
            dados = {"cliente_id": pedido.cliente_id, "data_pedido": pedido.data_pedido, "status": pedido.status}
            con.execute(text(sql), dados)
        return {"mensagem": "Pedido cadastrado com sucesso!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


@router.get('/{id}')
def get_one(id: int):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = """SELECT p.id, p.cliente_id, c.nome_cliente, p.data_pedido, p.status
                     FROM pedidos p
                     LEFT JOIN clientes c ON p.cliente_id = c.id
                     WHERE p.id = :id"""
            resultado = con.execute(text(sql), {"id": id}).mappings().one_or_none()
            if resultado is None:
                raise HTTPException(status_code=404, detail="Pedido não encontrado")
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
            sql = """SELECT p.id, p.cliente_id, c.nome_cliente, p.data_pedido, p.status
                     FROM pedidos p
                     LEFT JOIN clientes c ON p.cliente_id = c.id"""
            resultado = con.execute(text(sql)).mappings().all()
            return resultado
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


@router.put('/{id}')
def atualizar(id: int, pedido: Pedido):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql_check = "SELECT id FROM pedidos WHERE id = :id"
            existe = con.execute(text(sql_check), {"id": id}).fetchone()
            if not existe:
                raise HTTPException(status_code=404, detail="Pedido não encontrado para atualização")
            sql_update = "UPDATE pedidos SET cliente_id = :cliente_id, data_pedido = :data_pedido, status = :status WHERE id = :id"
            con.execute(text(sql_update), {"id": id, "cliente_id": pedido.cliente_id, "data_pedido": pedido.data_pedido, "status": pedido.status})
        return {"mensagem": f"Pedido com ID {id} atualizado com sucesso!"}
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
            sql_check = "SELECT id FROM pedidos WHERE id = :id"
            existe = con.execute(text(sql_check), {"id": id}).fetchone()
            if not existe:
                raise HTTPException(status_code=404, detail="Pedido não encontrado para exclusão")
            con.execute(text("DELETE FROM pedidos WHERE id = :id"), {"id": id})
        return {"mensagem": f"Pedido com ID {id} deletado com sucesso!"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()