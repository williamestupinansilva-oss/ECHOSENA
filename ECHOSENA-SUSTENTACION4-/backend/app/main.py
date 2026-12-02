import os

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.routes import (
    auth, usuarios, categoria, noticias, imagenes_noticia, medios_noticia,
    comentarios, reportes, verificaciones, evidencias
)

app = FastAPI(
    title="EchoSena API",
    description="API para la gestión de noticias y verificación de información",
    version="1.1.0",
)

raw_origins = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173",
)
allowed_origins = [
    origin.strip().rstrip("/")
    for origin in raw_origins.split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

for router in (
    auth.router, usuarios.router, categoria.router, noticias.router,
    imagenes_noticia.router, medios_noticia.router, comentarios.router,
    reportes.router, verificaciones.router, evidencias.router,
):
    app.include_router(router)


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"detail": "Revisa los datos enviados y completa los campos solicitados."},
    )


@app.exception_handler(HTTPException)
async def http_error_handler(request: Request, exc: HTTPException):
    safe_messages = {
        401: "Necesitas iniciar sesión para realizar esta acción.",
        403: "No tienes permisos para realizar esta acción.",
        404: "No encontramos el recurso solicitado.",
        405: "Esta acción no está disponible.",
        409: "La operación entra en conflicto con información existente.",
        413: "El archivo o la solicitud supera el límite permitido.",
    }
    detail = exc.detail if isinstance(exc.detail, str) else None
    message = detail or safe_messages.get(exc.status_code, "No se pudo completar la solicitud.")
    return JSONResponse(status_code=exc.status_code, content={"detail": message})


@app.exception_handler(Exception)
async def unexpected_error_handler(request: Request, exc: Exception):
    # No se expone la excepción para evitar filtrar rutas, SQL o detalles internos.
    return JSONResponse(
        status_code=500,
        content={"detail": "Ocurrió un problema inesperado. Intenta nuevamente más tarde."},
    )


@app.get("/")
def inicio():
    return {"mensaje": "EchoSena API funcionando", "version": "1.1.0"}


@app.get("/health")
@app.get("/api/health")
def health():
    return {"status": "ok", "service": "echosena-api"}