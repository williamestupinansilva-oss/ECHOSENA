"""Smoke E2E HTTP contra una instancia levantada, no contra mocks.

Uso:
  ECHOSENA_BASE_URL=http://127.0.0.1:8000 \
  ECHOSENA_ADMIN_EMAIL=admin.demo@echosena.example.com \
  ECHOSENA_ADMIN_PASSWORD='...' \
  python backend/tests/e2e_smoke.py
"""
import os
import sys
import uuid
import httpx

BASE = os.getenv("ECHOSENA_BASE_URL", "http://127.0.0.1:8000").rstrip("/")
EMAIL = os.getenv("ECHOSENA_ADMIN_EMAIL", "admin.demo@echosena.example.com")
PASSWORD = os.getenv("ECHOSENA_ADMIN_PASSWORD")
if not PASSWORD:
    raise SystemExit("Define ECHOSENA_ADMIN_PASSWORD para ejecutar el smoke E2E.")


def expect(response, status, label):
    if response.status_code != status:
        raise AssertionError(f"{label}: esperado {status}, recibido {response.status_code}: {response.text[:240]}")
    return response.json() if response.content else None


def main():
    with httpx.Client(base_url=BASE, timeout=15) as client:
        expect(client.get("/api/health"), 200, "health")
        token = expect(client.post("/api/auth/login", json={"correo": EMAIL, "password": PASSWORD}), 200, "login")["access_token"]
        client.headers["Authorization"] = f"Bearer {token}"
        for path in ("/api/usuarios/", "/api/categorias/", "/api/reportes/", "/api/verificaciones/", "/api/evidencias/"):
            expect(client.get(path), 200, f"listar {path}")
        news = expect(client.get("/api/noticias/"), 200, "listar noticias")
        if not news:
            raise AssertionError("El seed debe incluir al menos una noticia para la prueba E2E.")
        category_name = f"E2E-{uuid.uuid4().hex[:8]}"
        category = expect(client.post("/api/categorias/", json={"nombre": category_name, "descripcion": "Creada por smoke E2E"}), 201, "crear categoría")
        expect(client.put(f"/api/categorias/{category['id']}", json={"nombre": category_name + "-edit", "descripcion": "Actualizada"}), 200, "actualizar categoría")
        expect(client.delete(f"/api/categorias/{category['id']}"), 200, "eliminar categoría")
        verification = expect(client.post("/api/verificaciones/", json={"noticia_id": news[0]["id"], "observaciones": "E2E"}), 201, "crear verificación")
        expect(client.put(f"/api/verificaciones/{verification['id']}", json={"estado": "VERIFICADA", "observaciones": "E2E validada"}), 200, "actualizar verificación")
        evidence = expect(client.post("/api/evidencias/", json={"verificacion_id": verification["id"], "nombre": "Fuente E2E", "descripcion": "Prueba", "url": "https://example.com"}), 201, "crear evidencia")
        expect(client.put(f"/api/evidencias/{evidence['id']}", json={"nombre": "Fuente E2E actualizada"}), 200, "actualizar evidencia")
        expect(client.delete(f"/api/evidencias/{evidence['id']}"), 200, "eliminar evidencia")
        expect(client.delete(f"/api/verificaciones/{verification['id']}"), 200, "eliminar verificación")
    print("E2E smoke PASS: health, login, listados y CRUD de categorías/verificaciones/evidencias.")


if __name__ == "__main__":
    try:
        main()
    except (httpx.HTTPError, AssertionError) as exc:
        print(f"E2E smoke FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
