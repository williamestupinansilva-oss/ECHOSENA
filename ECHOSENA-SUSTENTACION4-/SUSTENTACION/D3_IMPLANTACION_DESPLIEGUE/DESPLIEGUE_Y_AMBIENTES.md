# D3 — Implantación, despliegue y ambientes

## Ambientes

- **Desarrollo:** ejecución local con `.env` privado, Vite y Uvicorn.
- **Demo interna:** Docker Compose o instalación nativa con datos ficticios.
- **Producción:** fuera del alcance actual; requiere secretos administrados, URL pública, almacenamiento durable y políticas de respaldo.

## Criterios de aceptación

1. API responde disponibilidad.
2. La interfaz carga sin pantalla en blanco.
3. La carga inicial produce datos demo.
4. Inicio de sesión de Usuario y Administrador funciona.
5. El flujo editorial termina en catálogo público.
6. Pruebas, compilación y prueba E2E rápida pasan.

## Pendiente

Validar Docker Engine/MySQL y una URL accesible fuera del equipo de ejecución. No se debe presentar `localhost` como despliegue público.
