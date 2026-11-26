# D4 — Plan QA, métricas y análisis

## Comandos

```bash
PYTHONPATH=servidor pytest -q backend/tests
python -m compileall -q backend/app backend/tests
cd interfaz && npm run compilación
ECHOSENA_ADMIN_PASSWORD='...' python backend/tests/e2e_prueba rápida.py
```

## Métricas registradas

| Métrica | Resultado |
|---|---:|
| Pruebas servidor | 28 aprobadas |
| Compileall | Aprobado |
| Compilación Vite | Aprobado |
| Prueba E2E rápida por HTTP | Aprobado |
| Recorrido navegador | Aprobado con Usuario y Administrador |
| Advertencias | 1 deprecación no bloqueante Starlette/httpx |

No se incluye Vitest. Si el jurado exige análisis estático, ejecutar y conservar versión/salida de Ruff y ESLint antes de declarar ese subcriterio completo.
