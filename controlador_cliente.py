from fastapi import APIRouter, HTTPException, status
from cliente import Cliente
from sqlalchemy import create_engine, text

router = APIRouter(prefix="/cliente", tags=["Clientes"])


# inserção no banco "postgresql://usuario:senha@servidor:porta/banco"
DATABASE_URL = "postgresql://postgres:123@localhost:5432/lojinha"


# --- CREATE ---
@router.post('/', status_code=status.HTTP_201_CREATED)
def cadastrar(cliente: Cliente):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = """INSERT INTO public.clientes (nome_cliente, email, cidade)
                     VALUES (:nomezinho, :email, :cidade)"""
            dados = {
                "nomezinho": cliente.nome,
                "email": cliente.email,
                "cidade": cliente.cidade
            }
            con.execute(text(sql), dados)
        return {"mensagem": "Cliente cadastrado com sucesso!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


# --- READ (Get One) ---
@router.get('/{id}')
def getOne(id: int):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = """SELECT id, nome_cliente, email, cidade 
                     FROM public.clientes 
                     WHERE id = :id"""
            resultado = con.execute(text(sql), {"id": id}).mappings().one_or_none()

            if resultado is None:
                raise HTTPException(status_code=404, detail="Cliente não encontrado")

            return resultado
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


# --- READ (Get All) ---
@router.get('/')
def todos():
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = """SELECT id, nome_cliente, email, cidade 
                     FROM public.clientes"""
            resultado = con.execute(text(sql)).mappings().all()
            return resultado
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


# --- UPDATE ---
@router.put('/{id}')
def atualizar(id: int, cliente: Cliente):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql_check = "SELECT id FROM public.clientes WHERE id = :id"
            existe = con.execute(text(sql_check), {"id": id}).fetchone()

            if not existe:
                raise HTTPException(status_code=404, detail="Cliente não encontrado para atualização")

            sql_update = """UPDATE public.clientes 
                            SET nome_cliente = :nomezinho, email = :email, cidade = :cidade 
                            WHERE id = :id"""
            dados = {
                "id": id,
                "nomezinho": cliente.nome,
                "email": cliente.email,
                "cidade": cliente.cidade
            }
            con.execute(text(sql_update), dados)
        return {"mensagem": f"Cliente com ID {id} atualizado com sucesso!"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()


# --- DELETE ---
@router.delete("/{id}")
def deletar(id: int):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql_check = "SELECT id FROM public.clientes WHERE id = :id"
            existe = con.execute(text(sql_check), {"id": id}).fetchone()

            if not existe:
                raise HTTPException(status_code=404, detail="Cliente não encontrado para exclusão")

            sql_delete = "DELETE FROM public.clientes WHERE id = :id"
            con.execute(text(sql_delete), {"id": id})
        return {"mensagem": f"Cliente com ID {id} deletado com sucesso!"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        engine.dispose()