import uvicorn
from fastapi import FastAPI

from controlador_cliente import router as cliente_router
from controlador_marcas import router as marcas_router
from controlador_produtos import router as produtos_router
from controlador_pedidos import router as pedidos_router
from controlador_itens_compra import router as itens_compra_router

app = FastAPI()

app.include_router(cliente_router)
app.include_router(marcas_router)
app.include_router(produtos_router)
app.include_router(pedidos_router)
app.include_router(itens_compra_router)


if __name__ == '__main__':
    uvicorn.run(
        'main:app',
        host='0.0.0.0',
        port=8000,
        reload=True
    )