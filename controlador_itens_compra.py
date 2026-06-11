from fastapi import APIRouter, HTTPException, status
from sqlalchemy import create_engine, text
from itens_compra import ItemCompra

router = APIRouter(prefix="/itens_compra", tags=["ItensCompra"])

DATABASE_URL = "postgresql://postgres:123@localhost:5432/lojinha"


@router.post('/', status_code=status.HTTP_201_CREATED)
def cadastrar(item: ItemCompra):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = """INSERT INTO itens_compra (pedido_id, produto_id, quantidade, preco_unitario)
                     VALUES (:pedido_id, :produto_id, :quantidade, :preco_unitario)"""
            dados = {"pedido_id": item.pedido_id, "produto_id": item.produto_id, "quantidade": item.quantidade, "preco_unitario": item.preco_unitario}
            con.execute(text(sql), dados)
        return {"mensagem": "Item de compra cadastrado com sucesso!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


@router.get('/{pedido_id}')
def por_pedido(pedido_id: int):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = """SELECT ic.pedido_id, ic.produto_id, ic.quantidade, ic.preco_unitario, p.nome_produto
                     FROM itens_compra ic
                     LEFT JOIN produtos p ON ic.produto_id = p.id
                     WHERE ic.pedido_id = :pedido_id"""
            resultado = con.execute(text(sql), {"pedido_id": pedido_id}).mappings().all()
            return resultado
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


@router.delete('/{pedido_id}/{produto_id}')
def deletar(pedido_id: int, produto_id: int):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql_check = "SELECT pedido_id, produto_id FROM itens_compra WHERE pedido_id = :pedido_id AND produto_id = :produto_id"
            existe = con.execute(text(sql_check), {"pedido_id": pedido_id, "produto_id": produto_id}).fetchone()
            if not existe:
                raise HTTPException(status_code=404, detail="Item não encontrado para exclusão")
            con.execute(text("DELETE FROM itens_compra WHERE pedido_id = :pedido_id AND produto_id = :produto_id"), {"pedido_id": pedido_id, "produto_id": produto_id})
        return {"mensagem": "Item removido com sucesso"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()