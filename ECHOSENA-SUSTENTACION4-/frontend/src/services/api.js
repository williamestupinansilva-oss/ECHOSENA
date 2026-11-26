const API_URL = import.meta.env.VITE_API_URL || '/api'
const SESSION_KEY = 'echosena.session'

export function leerSesion() {
  try {
    return JSON.parse(window.sessionStorage.getItem(SESSION_KEY) || 'null')
  } catch {
    return null
  }
}

export function guardarSesion(session) {
  window.sessionStorage.setItem(SESSION_KEY, JSON.stringify(session))
}

export function borrarSesion() {
  window.sessionStorage.removeItem(SESSION_KEY)
}

function tokenActual() {
  return leerSesion()?.access_token || ''
}

async function request(path, options = {}) {
  const { headers: customHeaders, responseType, ...requestOptions } = options
  const headers = new Headers(customHeaders || {})
  const token = tokenActual()
  if (token) headers.set('Authorization', `Bearer ${token}`)
  if (requestOptions.body && !(requestOptions.body instanceof FormData) && !headers.has('Content-Type')) {
    headers.set('Content-Type', 'application/json')
  }

  const response = await fetch(`${API_URL}${path}`, {
    ...requestOptions,
    headers,
  })

  if (responseType === 'blob') {
    if (!response.ok) throw await crearError(response)
    return response.blob()
  }

  const text = await response.text()
  let data = null
  try {
    data = text ? JSON.parse(text) : null
  } catch {
    data = text
  }

  if (!response.ok) {
    throw new Error(mensajeError(response.status, data))
  }
  return data
}

async function crearError(response) {
  let data = null
  try { data = await response.clone().json() } catch { /* respuesta no JSON */ }
  return new Error(mensajeError(response.status, data))
}

function mensajeError(status, data) {
  const detail = data?.detail || data?.message
  if (typeof detail === 'string' && detail.length < 240) return detail
  const messages = {
    400: 'La solicitud no es válida. Revisa los datos.',
    401: 'Necesitas iniciar sesión para continuar.',
    403: 'No tienes permisos para realizar esta acción.',
    404: 'No encontramos la información solicitada.',
    409: 'La información ya existe o entra en conflicto.',
    413: 'El archivo supera el tamaño permitido.',
    422: 'Revisa los datos enviados y completa los campos solicitados.',
    500: 'Ocurrió un problema inesperado. Intenta nuevamente más tarde.',
  }
  return messages[status] || 'No se pudo completar la solicitud. Intenta nuevamente.'
}

export function iniciarSesion(correo, password) {
  return request('/auth/login', {
    method: 'POST',
    body: JSON.stringify({ correo, password }),
  })
}

export function registrarUsuario(nombre, correo, password) {
  return request('/usuarios/', {
    method: 'POST',
    body: JSON.stringify({ nombre, correo, password }),
  })
}

export function obtenerNoticias() {
  return request('/noticias/')
}

export function obtenerCategorias() {
  return request('/categorias/')
}

export function obtenerNoticia(id) {
  return request(`/noticias/${encodeURIComponent(id)}`)
}

export function crearNoticia({ categoria_id, titulo, contenido }) {
  return request('/noticias/', {
    method: 'POST',
    body: JSON.stringify({ categoria_id, titulo, contenido }),
  })
}

export function cambiarEstadoNoticia(id, estado, motivo_rechazo) {
  const body = { estado }
  if (motivo_rechazo !== undefined) body.motivo_rechazo = motivo_rechazo
  return request(`/noticias/${encodeURIComponent(id)}/estado`, {
    method: 'PATCH',
    body: JSON.stringify(body),
  })
}

export function obtenerMediosPorNoticia(noticiaId) {
  return request(`/medios-noticia/noticia/${encodeURIComponent(noticiaId)}`)
}

export function obtenerArchivoMedio(medioId) {
  return request(`/medios-noticia/${encodeURIComponent(medioId)}/archivo`, {
    responseType: 'blob',
  })
}

export function subirMedio(noticiaId, archivo, esPortada = false) {
  const form = new FormData()
  form.append('noticia_id', String(noticiaId))
  form.append('archivo', archivo)
  form.append('es_portada', String(esPortada))
  return request('/medios-noticia', { method: 'POST', body: form })
}

export function cambiarPortada(medioId) {
  return request(`/medios-noticia/${encodeURIComponent(medioId)}/portada`, {
    method: 'PATCH',
    body: JSON.stringify({}),
  })
}


export function obtenerUsuarios() { return request('/usuarios/') }
export function obtenerReportes() { return request('/reportes/') }
export function obtenerVerificaciones() { return request('/verificaciones/') }
export function obtenerEvidencias() { return request('/evidencias/') }

export function actualizarUsuario(id, datos) { return request(`/usuarios/${encodeURIComponent(id)}`, { method: 'PUT', body: JSON.stringify(datos) }) }
export function eliminarUsuario(id) { return request(`/usuarios/${encodeURIComponent(id)}`, { method: 'DELETE' }) }
export function crearCategoria(datos) { return request('/categorias/', { method: 'POST', body: JSON.stringify(datos) }) }
export function actualizarCategoria(id, datos) { return request(`/categorias/${encodeURIComponent(id)}`, { method: 'PUT', body: JSON.stringify(datos) }) }
export function eliminarCategoria(id) { return request(`/categorias/${encodeURIComponent(id)}`, { method: 'DELETE' }) }
export function actualizarReporte(id, datos) { return request(`/reportes/${encodeURIComponent(id)}`, { method: 'PUT', body: JSON.stringify(datos) }) }
export function eliminarReporte(id) { return request(`/reportes/${encodeURIComponent(id)}`, { method: 'DELETE' }) }
export function crearVerificacion(datos) { return request('/verificaciones/', { method: 'POST', body: JSON.stringify(datos) }) }
export function actualizarVerificacion(id, datos) { return request(`/verificaciones/${encodeURIComponent(id)}`, { method: 'PUT', body: JSON.stringify(datos) }) }
export function eliminarVerificacion(id) { return request(`/verificaciones/${encodeURIComponent(id)}`, { method: 'DELETE' }) }
export function crearEvidencia(datos) { return request('/evidencias/', { method: 'POST', body: JSON.stringify(datos) }) }
export function actualizarEvidencia(id, datos) { return request(`/evidencias/${encodeURIComponent(id)}`, { method: 'PUT', body: JSON.stringify(datos) }) }
export function eliminarEvidencia(id) { return request(`/evidencias/${encodeURIComponent(id)}`, { method: 'DELETE' }) }
