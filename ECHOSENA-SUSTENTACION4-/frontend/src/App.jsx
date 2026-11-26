import { useEffect, useMemo, useState } from 'react'
import {
  borrarSesion,
  cambiarEstadoNoticia,
  cambiarPortada,
  actualizarCategoria,
  actualizarEvidencia,
  actualizarReporte,
  actualizarUsuario,
  actualizarVerificacion,
  crearNoticia,
  crearCategoria,
  crearEvidencia,
  crearVerificacion,
  eliminarCategoria,
  eliminarEvidencia,
  eliminarReporte,
  eliminarUsuario,
  eliminarVerificacion,
  guardarSesion,
  iniciarSesion,
  leerSesion,
  obtenerArchivoMedio,
  obtenerCategorias,
  obtenerMediosPorNoticia,
  obtenerNoticia,
  obtenerNoticias,
  obtenerUsuarios,
  obtenerReportes,
  obtenerVerificaciones,
  obtenerEvidencias,
  registrarUsuario,
  subirMedio,
} from './services/api'

const MAX_IMAGENES = 5
const MAX_IMAGEN_BYTES = 5 * 1024 * 1024
const MAX_VIDEO_BYTES = 50 * 1024 * 1024
const TIPOS_IMAGEN = ['image/jpeg', 'image/png', 'image/webp']
const TIPOS_VIDEO = ['video/mp4', 'video/webm']

const coloresEstado = {
  Pendiente: 'status--pending',
  Publicado: 'status--accepted',
  Aceptado: 'status--accepted',
  Rechazado: 'status--rejected',
  Falsa: 'status--false',
  Corregida: 'status--corrected',
}

function estadoVisible(estado) {
  const value = String(estado || 'PENDIENTE').toUpperCase()
  if (value === 'PENDIENTE') return 'Pendiente'
  if (value === 'PUBLICADO' || value === 'PUBLICADA') return 'Publicado'
  if (value === 'RECHAZADO' || value === 'RECHAZADA') return 'Rechazado'
  if (value === 'FALSA') return 'Falsa'
  if (value === 'CORREGIDA') return 'Corregida'
  return estado || 'Pendiente'
}

function esPublicado(noticia) {
  return String(noticia?.estado || '').toUpperCase() === 'PUBLICADO'
}

function normalizarNoticia(noticia) {
  return {
    ...noticia,
    id: noticia?.id ?? noticia?.id_noticia ?? noticia?.noticia_id,
    titulo: noticia?.titulo ?? 'Sin título',
    categoria: noticia?.categoria?.nombre ?? noticia?.nombre_categoria ?? noticia?.categoria ?? 'Sin categoría',
    idCategoria: noticia?.categoria_id ?? noticia?.id_categoria ?? noticia?.categoria?.id,
    estado: noticia?.estado ?? 'PENDIENTE',
    fecha: noticia?.fecha_publicacion ?? noticia?.fecha_creacion ?? noticia?.fecha_actualizacion ?? null,
    descripcion: noticia?.resumen ?? noticia?.contenido ?? 'Sin descripción disponible.',
    contenido: noticia?.contenido ?? '',
    autor: noticia?.usuario?.nombre ?? noticia?.nombre_usuario ?? noticia?.autor ?? 'Usuario',
    userId: noticia?.usuario_id ?? noticia?.id_usuario ?? noticia?.usuario?.id,
    motivoRechazo: noticia?.motivo_rechazo ?? '',
  }
}

function formatearFecha(fecha) {
  if (!fecha) return 'Fecha no disponible'
  const value = new Date(fecha)
  if (Number.isNaN(value.getTime())) return String(fecha)
  return value.toLocaleDateString('es-CO', { day: '2-digit', month: 'short', year: 'numeric' })
}

function Estado({ children }) {
  const estado = estadoVisible(children)
  return <span className={`status ${coloresEstado[estado] ?? ''}`}><span className="status__dot" />{estado}</span>
}

function esAdmin(user) {
  const role = String(user?.rol || '').toUpperCase()
  return role === 'ADMIN' || role === 'ADMINISTRADOR'
}

function CoverThumbnail({ noticia }) {
  const [cover, setCover] = useState(null)
  const [failed, setFailed] = useState(false)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let cancelled = false
    let objectUrl = ''
    setCover(null)
    setFailed(false)
    setLoading(true)
    if (!noticia.id) {
      setLoading(false)
      return undefined
    }

    obtenerMediosPorNoticia(noticia.id)
      .then((medios) => (Array.isArray(medios) ? medios : []).find((medio) => medio.es_portada && medio.tipo === 'imagen'))
      .then(async (medio) => {
        if (!medio) {
          if (!cancelled) setLoading(false)
          return
        }
        const blob = await obtenerArchivoMedio(medio.id)
        const url = URL.createObjectURL(blob)
        if (cancelled) URL.revokeObjectURL(url)
        else {
          objectUrl = url
          setCover({ url, alt: medio.nombre_archivo || `Portada de ${noticia.titulo}` })
          setLoading(false)
        }
      })
      .catch(() => {
        if (!cancelled) {
          setFailed(true)
          setLoading(false)
        }
      })

    return () => {
      cancelled = true
      if (objectUrl) URL.revokeObjectURL(objectUrl)
    }
  }, [noticia.id, noticia.titulo])

  if (cover) return <img className="news-card__cover" src={cover.url} alt={cover.alt} />
  return <div className={`news-card__cover-placeholder${failed ? ' news-card__cover-placeholder--error' : ''}`} aria-label="Esta noticia no tiene una portada disponible">
    <span>{loading ? 'Cargando portada…' : failed ? 'Portada no disponible' : 'Sin imagen de portada'}</span>
  </div>
}

function MediaGallery({ noticia, user, refreshToken, onCoverChanged }) {
  const [medios, setMedios] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [coverBusy, setCoverBusy] = useState(null)

  useEffect(() => {
    let cancelled = false
    const objectUrls = []
    setLoading(true)
    setError('')
    setMedios([])

    async function load() {
      try {
        const list = await obtenerMediosPorNoticia(noticia.id)
        const records = Array.isArray(list) ? list : []
        const loaded = await Promise.all(records.map(async (medio) => {
          try {
            const blob = await obtenerArchivoMedio(medio.id)
            const url = URL.createObjectURL(blob)
            if (cancelled) URL.revokeObjectURL(url)
            else objectUrls.push(url)
            return { ...medio, objectUrl: cancelled ? '' : url }
          } catch (err) {
            return { ...medio, mediaError: err.message }
          }
        }))
        if (!cancelled) setMedios(loaded)
      } catch (err) {
        if (!cancelled) setError(`No se pudieron cargar los adjuntos: ${err.message}`)
      } finally {
        if (!cancelled) setLoading(false)
      }
    }
    load()
    return () => {
      cancelled = true
      objectUrls.forEach((url) => URL.revokeObjectURL(url))
    }
  }, [noticia.id, refreshToken])

  const ownPending = String(noticia.estado).toUpperCase() === 'PENDIENTE' && String(noticia.userId) === String(user?.id)
  const canChangeCover = esAdmin(user) || ownPending

  async function makeCover(medio) {
    setCoverBusy(medio.id)
    setError('')
    try {
      await cambiarPortada(medio.id)
      onCoverChanged()
    } catch (err) {
      setError(`No se pudo actualizar la portada: ${err.message}`)
    } finally {
      setCoverBusy(null)
    }
  }

  if (loading) return <p className="media-state" role="status">Cargando medios de la noticia…</p>
  return <div className="media-section" aria-label="Medios adjuntos">
    <h3>Imágenes y video</h3>
    {error && <p className="inline-error" role="alert">{error}</p>}
    {medios.length === 0 && !error && <p className="media-state">Esta noticia todavía no tiene medios adjuntos.</p>}
    <div className="image-list">
      {medios.map((medio, index) => <div className="media-item" key={medio.id ?? `${medio.nombre_archivo}-${index}`}>
        {medio.mediaError ? <div className="media-state media-state--error" role="status">No se pudo abrir {medio.nombre_archivo || 'este medio'}: {medio.mediaError}</div> : medio.objectUrl && medio.tipo === 'imagen' ? <img src={medio.objectUrl} alt={medio.nombre_archivo || `Imagen ${index + 1} de ${noticia.titulo}`} /> : medio.objectUrl && medio.tipo === 'video' ? <video src={medio.objectUrl} controls preload="metadata" aria-label={medio.nombre_archivo || `Video de ${noticia.titulo}`} /> : null}
        <div className="media-item__caption">
          <span>{medio.nombre_archivo || (medio.tipo === 'video' ? 'Video adjunto' : 'Imagen adjunta')}{medio.es_portada ? ' · Portada' : ''}</span>
          {canChangeCover && medio.tipo === 'imagen' && !medio.es_portada && <button type="button" className="text-button" disabled={coverBusy !== null} onClick={() => makeCover(medio)}>{coverBusy === medio.id ? 'Actualizando…' : 'Usar como portada'}</button>}
        </div>
      </div>)}
    </div>
  </div>
}

function NewsCard({ noticia, onOpen, showAuthor = false }) {
  return <article className="news-card">
    <CoverThumbnail noticia={noticia} />
    <div className="news-card__meta">
      <span className="category">{noticia.categoria}</span>
      <Estado>{noticia.estado}</Estado>
    </div>
    <h3>{noticia.titulo}</h3>
    <p>{noticia.descripcion}</p>
    <div className="news-card__bottom">
      <span>{showAuthor ? `${noticia.autor} · ` : ''}{formatearFecha(noticia.fecha)}</span>
      <button type="button" className="text-button" onClick={() => onOpen(noticia)}>Ver detalle</button>
    </div>
  </article>
}

function AuthDialog({ mode, onModeChange, onClose, onAuthenticated }) {
  const [nombre, setNombre] = useState('')
  const [correo, setCorreo] = useState('')
  const [password, setPassword] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [registered, setRegistered] = useState(false)

  async function submit(event) {
    event.preventDefault()
    setBusy(true)
    setError('')
    try {
      if (mode === 'register') {
        await registrarUsuario(nombre.trim(), correo.trim(), password)
        setRegistered(true)
        onModeChange('login')
        return
      }
      const result = await iniciarSesion(correo.trim(), password)
      if (!result?.access_token || !result?.usuario) throw new Error('La API no devolvió una sesión válida.')
      const session = { access_token: result.access_token, token_type: result.token_type || 'bearer', usuario: result.usuario }
      guardarSesion(session)
      onAuthenticated(session)
    } catch (err) {
      setError(err.message || 'No se pudo completar la operación.')
    } finally {
      setBusy(false)
    }
  }

  return <div className="modal-backdrop" onMouseDown={(event) => { if (event.target === event.currentTarget) onClose() }}>
    <section className="modal auth-modal" role="dialog" aria-modal="true" aria-labelledby="auth-title">
      <button type="button" className="modal__close" onClick={onClose} aria-label="Cerrar">×</button>
      <span className="eyebrow">Acceso a la comunidad</span>
      <h2 id="auth-title">{mode === 'register' ? 'Crear cuenta de Usuario' : 'Iniciar sesión'}</h2>
      {registered && mode === 'login' && <p className="notice-box" role="status">Cuenta creada. Ahora puedes iniciar sesión.</p>}
      <form className="stack-form" onSubmit={submit}>
        {mode === 'register' && <label>Nombre<input required autoComplete="name" value={nombre} onChange={(event) => setNombre(event.target.value)} /></label>}
        <label>Correo electrónico<input required type="email" autoComplete="email" value={correo} onChange={(event) => setCorreo(event.target.value)} /></label>
        <label>Contraseña<input required type="password" autoComplete={mode === 'register' ? 'new-password' : 'current-password'} value={password} onChange={(event) => setPassword(event.target.value)} /></label>
        {error && <p className="inline-error" role="alert">{error}</p>}
        <button className="button button--primary" type="submit" disabled={busy}>{busy ? 'Procesando…' : mode === 'register' ? 'Crear cuenta de Usuario' : 'Entrar'}</button>
      </form>
      <p className="auth-switch">{mode === 'register' ? '¿Ya tienes cuenta?' : '¿Aún no tienes cuenta?'}{' '}
        <button className="text-button" type="button" onClick={() => { setError(''); onModeChange(mode === 'register' ? 'login' : 'register') }}>{mode === 'register' ? 'Inicia sesión' : 'Regístrate como Usuario'}</button>
      </p>
      <p className="form-hint">El registro público crea únicamente cuentas de Usuario.</p>
    </section>
  </div>
}

function NewsComposer({ categorias, categoryError, onCreated, blocked }) {
  const [categoriaId, setCategoriaId] = useState('')
  const [titulo, setTitulo] = useState('')
  const [contenido, setContenido] = useState('')
  const [files, setFiles] = useState([])
  const [coverKey, setCoverKey] = useState('')
  const [previews, setPreviews] = useState({})
  const [validationMessage, setValidationMessage] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    const next = {}
    files.forEach((item) => { next[item.key] = URL.createObjectURL(item.file) })
    setPreviews(next)
    return () => Object.values(next).forEach((url) => URL.revokeObjectURL(url))
  }, [files])

  function addFiles(fileList, type) {
    const incoming = Array.from(fileList || [])
    const accepted = []
    const messages = []
    let imageCount = files.filter((item) => item.kind === 'image').length
    let hasVideo = files.some((item) => item.kind === 'video')
    for (const file of incoming) {
      if (type === 'image') {
        if (!TIPOS_IMAGEN.includes(file.type)) { messages.push(`${file.name}: usa JPEG, PNG o WebP.`); continue }
        if (file.size > MAX_IMAGEN_BYTES) { messages.push(`${file.name}: supera el límite de 5 MiB por imagen.`); continue }
        if (imageCount >= MAX_IMAGENES) { messages.push('Puedes adjuntar hasta cinco imágenes.'); continue }
        imageCount += 1
        accepted.push({ key: `${file.name}-${file.size}-${file.lastModified}-${Math.random()}`, file, kind: 'image' })
      } else {
        if (!TIPOS_VIDEO.includes(file.type)) { messages.push(`${file.name}: usa MP4 o WebM.`); continue }
        if (file.size > MAX_VIDEO_BYTES) { messages.push(`${file.name}: supera el límite de 50 MiB por video.`); continue }
        if (hasVideo) { messages.push('Solo puedes adjuntar un video.'); continue }
        hasVideo = true
        accepted.push({ key: `${file.name}-${file.size}-${file.lastModified}-${Math.random()}`, file, kind: 'video' })
      }
    }
    if (accepted.length) {
      const combined = [...files, ...accepted]
      setFiles(combined)
      if (!coverKey) {
        const firstImage = combined.find((item) => item.kind === 'image')
        if (firstImage) setCoverKey(firstImage.key)
      }
    }
    setValidationMessage(messages.join(' '))
  }

  function removeFile(key) {
    const next = files.filter((item) => item.key !== key)
    setFiles(next)
    if (coverKey === key) setCoverKey(next.find((item) => item.kind === 'image')?.key || '')
  }

  async function submit(event) {
    event.preventDefault()
    if (blocked) return
    setBusy(true)
    setError('')
    try {
      const result = await crearNoticia({ categoria_id: Number(categoriaId), titulo: titulo.trim(), contenido: contenido.trim() })
      const noticiaId = result?.id ?? result?.id_noticia ?? result?.noticia_id
      const task = {
        newsId: noticiaId,
        title: titulo.trim(),
        files: files.map((item) => ({ ...item, isCover: item.kind === 'image' && item.key === coverKey, status: 'pending', error: '' })),
      }
      setTitulo('')
      setContenido('')
      setCategoriaId('')
      setFiles([])
      setCoverKey('')
      if (!noticiaId && task.files.length) {
        task.files = task.files.map((item) => ({ ...item, status: 'error', error: 'La API creó la noticia, pero no devolvió su identificador; no se pudo adjuntar el archivo.' }))
      }
      await onCreated(task)
    } catch (err) {
      setError(`No se pudo crear la noticia: ${err.message}`)
    } finally {
      setBusy(false)
    }
  }

  return <form className="composer stack-form" onSubmit={submit}>
    <p className="form-hint">La noticia se crea en estado PENDIENTE. La revisión editorial decidirá su publicación.</p>
    <label>Categoría <span aria-hidden="true">*</span>
      <select required value={categoriaId} onChange={(event) => setCategoriaId(event.target.value)}>
        <option value="">Selecciona una categoría existente</option>
        {categorias.map((cat) => <option key={cat.id ?? cat.id_categoria} value={cat.id ?? cat.id_categoria}>{cat.nombre}</option>)}
      </select>
    </label>
    {categoryError && <p className="inline-error" role="alert">{categoryError}</p>}
    <label>Título<input required maxLength="200" value={titulo} onChange={(event) => setTitulo(event.target.value)} placeholder="Un titular claro y verificable" /></label>
    <label>Contenido<textarea required rows="7" value={contenido} onChange={(event) => setContenido(event.target.value)} placeholder="Incluye los datos y el contexto de la noticia." /></label>
    <div className="upload-fields">
      <label className="upload-control">Imágenes (JPEG, PNG o WebP)
        <input type="file" accept="image/jpeg,image/png,image/webp" multiple disabled={blocked} onChange={(event) => { addFiles(event.target.files, 'image'); event.target.value = '' }} />
        <small>Hasta 5 imágenes, 5 MiB cada una.</small>
      </label>
      <label className="upload-control">Video (MP4 o WebM)
        <input type="file" accept="video/mp4,video/webm" disabled={blocked} onChange={(event) => { addFiles(event.target.files, 'video'); event.target.value = '' }} />
        <small>Un video de hasta 50 MiB.</small>
      </label>
    </div>
    <p className="form-hint">Los límites se validan aquí para ayudarte; el servidor es la autoridad final.</p>
    {validationMessage && <p className="inline-error" role="alert">{validationMessage}</p>}
    {files.length > 0 && <fieldset className="selected-media">
      <legend>Previsualizar y organizar medios</legend>
      <p className="form-hint">Selecciona como máximo una imagen de portada. El video no puede ser portada.</p>
      <div className="selected-media__grid">
        {files.map((item) => <div className="selected-media__item" key={item.key}>
          {item.kind === 'image' ? <img src={previews[item.key]} alt={`Vista previa de ${item.file.name}`} /> : <video src={previews[item.key]} controls preload="metadata" aria-label={`Vista previa de ${item.file.name}`} />}
          <div className="selected-media__info">
            <span className="filename">{item.file.name}</span>
            {item.kind === 'image' && <label className="cover-choice"><input type="radio" name="cover" checked={coverKey === item.key} onChange={() => setCoverKey(item.key)} /> Portada</label>}
            <button type="button" className="text-button remove-file" onClick={() => removeFile(item.key)}>Quitar</button>
          </div>
        </div>)}
      </div>
    </fieldset>}
    {error && <p className="inline-error" role="alert">{error}</p>}
    <button className="button button--primary" type="submit" disabled={busy || blocked || categorias.length === 0}>{busy ? 'Creando noticia…' : blocked ? 'Resuelve o descarta adjuntos fallidos antes de continuar' : 'Enviar a revisión'}</button>
  </form>
}


function AdminDashboard() {
  const [data, setData] = useState({ usuarios: [], categorias: [], reportes: [], verificaciones: [], evidencias: [] })
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [message, setMessage] = useState('')
  const [updated, setUpdated] = useState(null)
  const [busy, setBusy] = useState(false)
  const [activeModule, setActiveModule] = useState('resumen')
  const [forms, setForms] = useState({ categoria: { nombre: '', descripcion: '' }, verificacion: { noticia_id: '', observaciones: '' }, evidencia: { verificacion_id: '', nombre: '', descripcion: '', url: '' } })

  async function load() {
    setLoading(true); setError('')
    try {
      const [usuarios, categorias, reportes, verificaciones, evidencias] = await Promise.all([obtenerUsuarios(), obtenerCategorias(), obtenerReportes(), obtenerVerificaciones(), obtenerEvidencias()])
      setData({ usuarios: usuarios || [], categorias: categorias || [], reportes: reportes || [], verificaciones: verificaciones || [], evidencias: evidencias || [] })
      setUpdated(new Date())
    } catch (err) { setError(err.message || 'No se pudo cargar el centro de gestión.') } finally { setLoading(false) }
  }
  useEffect(() => { load() }, [])
  async function action(operation, success) {
    setBusy(true); setError(''); setMessage('')
    try { await operation(); setMessage(success); await load() } catch (err) { setError(err.message || 'No se pudo completar la operación.') } finally { setBusy(false) }
  }
  function setForm(group, key, value) { setForms((current) => ({ ...current, [group]: { ...current[group], [key]: value } })) }
  function confirmAction(label, operation, success) { if (window.confirm(`¿Confirmas ${label}?`)) action(operation, success) }
  const field = (group, key, label, type = 'text') => <label className="form-field" key={key}><span>{label}</span><input type={type} value={forms[group][key]} onChange={(event) => setForm(group, key, event.target.value)} required={!['descripcion', 'url', 'observaciones'].includes(key)} /></label>
  const modules = [['resumen', 'Resumen', 'Vista general'], ['categorias', 'Categorías', `${data.categorias.length} registros`], ['reportes', 'Reportes', `${data.reportes.length} registros`], ['verificaciones', 'Verificaciones', `${data.verificaciones.length} registros`], ['usuarios', 'Usuarios', `${data.usuarios.length} registros`], ['evidencias', 'Evidencias', `${data.evidencias.length} registros`]]
  const cards = [['usuarios', 'Usuarios', data.usuarios.length, 'Cuentas registradas'], ['categorias', 'Categorías', data.categorias.length, 'Clasificación editorial'], ['reportes', 'Reportes', data.reportes.length, 'Casos para seguimiento'], ['verificaciones', 'Verificaciones', data.verificaciones.length, 'Revisiones registradas'], ['evidencias', 'Evidencias', data.evidencias.length, 'Fuentes asociadas']]
  const moduleTitle = modules.find(([key]) => key === activeModule)?.[1] || 'Resumen'
  return <section className="section admin-section" id="gestion">
    <div className="admin-heading"><div><span className="eyebrow">Panel interno</span><h2>Centro de gestión</h2><p className="section-intro">Un espacio ordenado para revisar, administrar y dar seguimiento a la información.</p></div><button type="button" className="button button--outline" onClick={load} disabled={loading}>{loading ? 'Actualizando…' : 'Actualizar datos'}</button></div>
    {error && <div className="notice-box notice-box--error" role="alert">{error}<button type="button" className="text-button retry-button" onClick={load}>Reintentar</button></div>}
    {message && <div className="notice-box notice-box--success" role="status">{message}</div>}
    <nav className="admin-nav" aria-label="Módulos administrativos">{modules.map(([key, label, hint]) => <button key={key} type="button" className={`admin-nav__item ${activeModule === key ? 'admin-nav__item--active' : ''}`} onClick={() => setActiveModule(key)}><strong>{label}</strong><small>{hint}</small></button>)}</nav>
    {loading ? <div className="admin-loading">Cargando información del centro de gestión…</div> : !error && <>
      {activeModule === 'resumen' && <div className="admin-overview"><div className="admin-metrics">{cards.map(([key, title, count, caption]) => <button type="button" className="admin-metric admin-metric--link" key={key} onClick={() => setActiveModule(key)}><strong>{count}</strong><span>{title}</span><small>{caption}</small><em>Ver módulo →</em></button>)}</div><div className="admin-overview-grid"><article className="admin-callout"><span className="eyebrow">Ruta recomendada</span><h3>Revisa primero la cola editorial</h3><p>Los aportes pendientes esperan una decisión de publicación o rechazo.</p><a className="button button--primary" href="#revision">Ir a revisión</a></article><article className="admin-callout admin-callout--soft"><span className="eyebrow">Estado del sistema</span><h3>Todo está listo para operar</h3><p>Última actualización: {updated?.toLocaleTimeString('es-CO') || 'pendiente'}.</p><p className="form-hint">Usa el menú superior para entrar directamente a cada módulo.</p></article></div></div>}
      {activeModule !== 'resumen' && <div className="admin-module"><div className="admin-module__heading"><div><span className="eyebrow">Módulo administrativo</span><h3>{moduleTitle}</h3><p className="form-hint">Gestiona solo la información de esta sección. Las acciones destructivas piden confirmación.</p></div><button type="button" className="text-button" onClick={() => setActiveModule('resumen')}>← Volver al resumen</button></div>
        {activeModule === 'categorias' && <div className="admin-panel"><form onSubmit={(event) => { event.preventDefault(); action(() => crearCategoria(forms.categoria), 'Categoría creada correctamente.') }}><div className="form-grid">{field('categoria', 'nombre', 'Nombre')}{field('categoria', 'descripcion', 'Descripción')}</div><button className="button button--primary" disabled={busy}>Crear categoría</button></form><ul className="admin-list">{data.categorias.map((item) => <li key={item.id}><strong>#{item.id} {item.nombre}</strong><span>{item.descripcion || 'Sin descripción'}</span><div className="admin-row-actions"><button className="text-button" onClick={() => { const nombre = window.prompt('Nuevo nombre de categoría', item.nombre); if (nombre?.trim()) action(() => actualizarCategoria(item.id, { nombre: nombre.trim() }), 'Categoría actualizada correctamente.') }}>Editar</button><button className="text-button text-button--danger" onClick={() => confirmAction('eliminar esta categoría', () => eliminarCategoria(item.id), 'Categoría eliminada correctamente.')}>Eliminar</button></div></li>)}</ul></div>}
        {activeModule === 'reportes' && <div className="admin-panel"><p className="admin-module__hint">Cambia el estado desde el selector. Los reportes son casos para seguimiento editorial.</p><ul className="admin-list">{data.reportes.map((item) => <li key={item.id}><strong>Reporte #{item.id}</strong><span>{item.motivo}</span><StatusBadge value={item.estado} /><div className="admin-row-actions"><select aria-label={`Estado del reporte ${item.id}`} value={item.estado} onChange={(event) => action(() => actualizarReporte(item.id, { estado: event.target.value }), 'Reporte actualizado correctamente.')}><option>Pendiente</option><option>Aceptado</option><option>Rechazado</option></select><button className="text-button text-button--danger" onClick={() => confirmAction('eliminar este reporte', () => eliminarReporte(item.id), 'Reporte eliminado correctamente.')}>Eliminar</button></div></li>)}</ul></div>}
        {activeModule === 'verificaciones' && <div className="admin-panel"><form onSubmit={(event) => { event.preventDefault(); action(() => crearVerificacion({ noticia_id: Number(forms.verificacion.noticia_id), observaciones: forms.verificacion.observaciones }), 'Verificación creada correctamente.') }}><div className="form-grid">{field('verificacion', 'noticia_id', 'ID de noticia', 'number')}{field('verificacion', 'observaciones', 'Observaciones')}</div><button className="button button--primary" disabled={busy}>Crear verificación</button></form><ul className="admin-list">{data.verificaciones.map((item) => <li key={item.id}><strong>Noticia #{item.noticia_id}</strong><span>{item.observaciones || 'Sin observaciones'}</span><StatusBadge value={item.estado} /><div className="admin-row-actions"><select aria-label={`Estado de la verificación ${item.id}`} value={item.estado} onChange={(event) => action(() => actualizarVerificacion(item.id, { estado: event.target.value }), 'Verificación actualizada correctamente.')}>{['PENDIENTE', 'VERIFICADA', 'FALSA', 'RECTIFICADA'].map((state) => <option key={state}>{state}</option>)}</select><button className="text-button text-button--danger" onClick={() => confirmAction('eliminar esta verificación', () => eliminarVerificacion(item.id), 'Verificación eliminada correctamente.')}>Eliminar</button></div></li>)}</ul></div>}
        {activeModule === 'usuarios' && <div className="admin-panel"><p className="admin-module__hint">El registro público crea usuarios. Desde aquí el administrador puede ajustar roles o retirar cuentas de prueba.</p><ul className="admin-list">{data.usuarios.map((item) => <li key={item.id}><strong>{item.nombre}</strong><span>{item.correo}</span><StatusBadge value={item.rol} /><div className="admin-row-actions"><select aria-label={`Rol de ${item.nombre}`} value={item.rol} onChange={(event) => action(() => actualizarUsuario(item.id, { nombre: item.nombre, correo: item.correo, rol: event.target.value }), 'Usuario actualizado correctamente.')}><option>Usuario</option><option>Administrador</option></select><button className="text-button text-button--danger" onClick={() => confirmAction('eliminar este usuario', () => eliminarUsuario(item.id), 'Usuario eliminado correctamente.')}>Eliminar</button></div></li>)}</ul></div>}
        {activeModule === 'evidencias' && <div className="admin-panel"><form onSubmit={(event) => { event.preventDefault(); action(() => crearEvidencia({ ...forms.evidencia, verificacion_id: Number(forms.evidencia.verificacion_id) }), 'Evidencia creada correctamente.') }}><div className="form-grid">{field('evidencia', 'verificacion_id', 'ID de verificación', 'number')}{field('evidencia', 'nombre', 'Nombre')}{field('evidencia', 'descripcion', 'Descripción')}{field('evidencia', 'url', 'URL')}</div><button className="button button--primary" disabled={busy}>Crear evidencia</button></form><ul className="admin-list">{data.evidencias.map((item) => <li key={item.id}><strong>{item.nombre}</strong><span>{item.descripcion || 'Sin descripción'}</span><div className="admin-row-actions"><button className="text-button" onClick={() => { const nombre = window.prompt('Nuevo nombre de evidencia', item.nombre); if (nombre?.trim()) action(() => actualizarEvidencia(item.id, { nombre: nombre.trim() }), 'Evidencia actualizada correctamente.') }}>Editar</button><button className="text-button text-button--danger" onClick={() => confirmAction('eliminar esta evidencia', () => eliminarEvidencia(item.id), 'Evidencia eliminada correctamente.')}>Eliminar</button></div></li>)}</ul></div>}
      </div>}
    </>}
  </section>
}

function StatusBadge({ value }) { return <span className="status status--accepted"><span className="status__dot" />{value || 'Sin estado'}</span> }

function App() {
  const [session, setSession] = useState(() => leerSesion())
  const user = session?.usuario || null
  const admin = esAdmin(user)
  const [noticias, setNoticias] = useState([])
  const [categorias, setCategorias] = useState([])
  const [busqueda, setBusqueda] = useState('')
  const [categoriaSeleccionada, setCategoriaSeleccionada] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [categoryError, setCategoryError] = useState('')
  const [refreshKey, setRefreshKey] = useState(0)
  const [selected, setSelected] = useState(null)
  const [detailLoading, setDetailLoading] = useState(false)
  const [detailError, setDetailError] = useState('')
  const [mediaRefresh, setMediaRefresh] = useState(0)
  const [authMode, setAuthMode] = useState('')
  const [uploadTask, setUploadTask] = useState(null)
  const [uploadBusy, setUploadBusy] = useState(false)
  const [rejecting, setRejecting] = useState(false)
  const [rejectReason, setRejectReason] = useState('')
  const [reviewBusy, setReviewBusy] = useState(false)
  const [reviewError, setReviewError] = useState('')
  const [reviewMessage, setReviewMessage] = useState('')

  useEffect(() => {
    let active = true
    async function load() {
      setLoading(true)
      setError('')
      try {
        const data = await obtenerNoticias()
        if (active) setNoticias(Array.isArray(data) ? data.map(normalizarNoticia) : [])
      } catch (err) {
        if (active) setError(`No se pudieron cargar las noticias: ${err.message}`)
      } finally {
        if (active) setLoading(false)
      }
    }
    load()
    return () => { active = false }
  }, [user?.id, user?.rol, refreshKey])

  useEffect(() => {
    let active = true
    obtenerCategorias()
      .then((data) => { if (active) setCategorias(Array.isArray(data) ? data : []) })
      .catch((err) => { if (active) setCategoryError(`No se pudieron cargar las categorías: ${err.message}`) })
    return () => { active = false }
  }, [])

  const publicNews = useMemo(() => {
    const term = busqueda.trim().toLocaleLowerCase('es')
    return noticias.filter((news) => {
      if (!esPublicado(news)) return false
      const matchesText = `${news.titulo} ${news.categoria} ${news.descripcion}`.toLocaleLowerCase('es').includes(term)
      const matchesCategory = !categoriaSeleccionada || String(news.idCategoria) === String(categoriaSeleccionada)
      return matchesText && matchesCategory
    })
  }, [noticias, busqueda, categoriaSeleccionada])

  const ownNews = useMemo(() => noticias.filter((news) => String(news.userId) === String(user?.id)), [noticias, user?.id])
  const pendingNews = useMemo(() => noticias.filter((news) => String(news.estado).toUpperCase() === 'PENDIENTE'), [noticias])
  const failedUploads = uploadTask?.files.filter((item) => item.status === 'error') || []

  function refreshNews() { setRefreshKey((value) => value + 1) }

  function updateTaskFile(newsId, fileKey, updates) {
    setUploadTask((current) => current?.newsId === newsId ? {
      ...current,
      files: current.files.map((item) => item.key === fileKey ? { ...item, ...updates } : item),
    } : current)
  }

  async function uploadRemaining(task) {
    if (!task?.newsId) return
    setUploadBusy(true)
    for (const item of task.files) {
      if (item.status === 'done') continue
      updateTaskFile(task.newsId, item.key, { status: 'uploading', error: '' })
      try {
        await subirMedio(task.newsId, item.file, item.kind === 'image' && item.isCover)
        updateTaskFile(task.newsId, item.key, { status: 'done', error: '' })
      } catch (err) {
        updateTaskFile(task.newsId, item.key, { status: 'error', error: err.message })
      }
    }
    setUploadBusy(false)
    refreshNews()
  }

  async function handleCreated(task) {
    setUploadTask(task)
    setReviewMessage('')
    if (task.files.length) await uploadRemaining(task)
    else refreshNews()
  }

  function discardFailedUploads() {
    setUploadTask((current) => current ? { ...current, files: current.files.filter((item) => item.status !== 'error') } : current)
  }

  async function openNews(news) {
    setSelected(news)
    setDetailLoading(true)
    setDetailError('')
    setRejecting(false)
    setRejectReason('')
    setReviewError('')
    setReviewMessage('')
    try {
      const detail = await obtenerNoticia(news.id)
      setSelected((current) => current?.id === news.id ? normalizarNoticia(detail) : current)
    } catch (err) {
      setDetailError(`No se pudo actualizar el detalle desde la API: ${err.message}. Se muestra la información disponible en el listado.`)
    } finally {
      setDetailLoading(false)
    }
  }

  function closeDetail() {
    setSelected(null)
    setDetailError('')
    setReviewError('')
  }

  async function publishNews() {
    if (!selected) return
    setReviewBusy(true)
    setReviewError('')
    try {
      await cambiarEstadoNoticia(selected.id, 'PUBLICADO')
      setSelected((current) => current ? { ...current, estado: 'PUBLICADO' } : current)
      setReviewMessage('La noticia fue publicada.')
      refreshNews()
    } catch (err) {
      setReviewError(`No se pudo publicar la noticia: ${err.message}`)
    } finally {
      setReviewBusy(false)
    }
  }

  async function rejectNews(event) {
    event.preventDefault()
    if (!rejectReason.trim() || !selected) return
    setReviewBusy(true)
    setReviewError('')
    try {
      await cambiarEstadoNoticia(selected.id, 'RECHAZADO', rejectReason.trim())
      setSelected((current) => current ? { ...current, estado: 'RECHAZADO', motivoRechazo: rejectReason.trim() } : current)
      setReviewMessage('La noticia fue rechazada y el motivo quedó registrado.')
      setRejecting(false)
      refreshNews()
    } catch (err) {
      setReviewError(`No se pudo rechazar la noticia: ${err.message}`)
    } finally {
      setReviewBusy(false)
    }
  }

  function logout() {
    borrarSesion()
    setSession(null)
    setUploadTask(null)
    setSelected(null)
    refreshNews()
  }

  const availableStates = [
    ['Pendiente', 'La revisión editorial todavía está en proceso.'],
    ['Publicado', 'La noticia fue aprobada para consulta pública.'],
    ['Rechazado', 'La noticia no fue aprobada; el motivo se informa a quien la envió.'],
  ]

  return <div className="app-shell">
    <header className="topbar">
      <a className="brand" href="#inicio" aria-label="EchoSena inicio">
    <img
      className="brand__logo"
      src="/logo.jpeg"
      alt="Logo de EchoSena"
   />
      </a>
      <nav className="nav" aria-label="Navegación principal">
        <a className="nav__link nav__link--active" href="#noticias">Noticias</a>
        {user && !admin && <><a className="nav__link" href="#mis-aportes">Mis aportes</a><a className="nav__link" href="#nuevo-aporte">Enviar noticia</a></>}
        {admin && <a className="nav__link" href="#revision">Cola de revisión{pendingNews.length > 0 ? ` (${pendingNews.length})` : ''}</a>}
        <a className="nav__link" href="#verificacion">Criterios</a>
      </nav>
      <div className="account-actions">
        {user ? <><span className="account-name">{user.nombre} <small>{admin ? 'Administrador' : 'Usuario'}</small></span><button className="button button--outline" type="button" onClick={logout}>Cerrar sesión</button></> : <><button className="button button--outline" type="button" onClick={() => setAuthMode('login')}>Iniciar sesión</button><button className="button button--primary" type="button" onClick={() => setAuthMode('register')}>Participar</button></>}
      </div>
    </header>

    <main id="inicio">
      <section className="hero">
        <div className="hero__content">
          <span className="eyebrow">Antes de compartir, verifica.</span>
          <h1>La información también <span>se contrasta.</span></h1>
          <p>EchoSena organiza noticias y verificaciones para ayudar a distinguir información confiable de contenido que necesita revisión.</p>
          <div className="hero__actions"><a className="button button--primary" href="#noticias">Explorar noticias</a>{!user && <button className="button button--ghost" type="button" onClick={() => setAuthMode('register')}>Enviar un aporte</button>}</div>
        </div>
        <div className="verification-card" id="verificacion">
          <div className="verification-card__header"><span className="icon-box">✓</span><div><strong>Estado editorial</strong><small>{selected ? `Noticia #${selected.id}` : 'Consulta pública'}</small></div></div>
          <div className="verification-card__body"><Estado>{selected?.estado || publicNews[0]?.estado || 'PUBLICADO'}</Estado><p>{selected?.titulo || 'Las noticias visibles al público han sido aprobadas para publicación.'}</p></div>
          <div className="verification-card__footer"><span>Última publicación</span><strong>{formatearFecha(selected?.fecha || publicNews[0]?.fecha)}</strong></div>
        </div>
      </section>

      <section className="section" id="noticias">
        <div className="section-heading"><div><span className="eyebrow">Actualidad</span><h2>Noticias publicadas</h2><p className="section-intro">Busca y filtra el contenido aprobado para consulta pública.</p></div>
          <div className="filters"><label className="search"><span aria-hidden="true">⌕</span><input value={busqueda} onChange={(event) => setBusqueda(event.target.value)} placeholder="Buscar noticia…" aria-label="Buscar noticias publicadas" /></label>
            <label className="sr-only" htmlFor="category-filter">Filtrar por categoría</label><select id="category-filter" className="category-select" value={categoriaSeleccionada} onChange={(event) => setCategoriaSeleccionada(event.target.value)}><option value="">Todas las categorías</option>{categorias.map((cat) => <option key={cat.id ?? cat.id_categoria} value={cat.id ?? cat.id_categoria}>{cat.nombre}</option>)}</select>
          </div>
        </div>
        {loading && <div className="notice-box" role="status">Cargando noticias…</div>}
        {error && <div className="notice-box notice-box--error" role="alert">{error}<button type="button" className="text-button retry-button" onClick={refreshNews}>Reintentar</button></div>}
        {!loading && !error && <div className="news-grid">{publicNews.map((news) => <NewsCard key={news.id} noticia={news} onOpen={openNews} />)}</div>}
        {!loading && !error && publicNews.length === 0 && <div className="notice-box">No hay noticias publicadas que coincidan con la búsqueda.</div>}
      </section>

      {user && !admin && <>
        <section className="section section--contributions" id="mis-aportes">
          <div className="section-heading"><div><span className="eyebrow">Tu participación</span><h2>Mis aportes</h2><p className="section-intro">Consulta el estado y los adjuntos de las noticias que has enviado.</p></div></div>
          {ownNews.length === 0 ? <div className="notice-box">Todavía no has enviado noticias.</div> : <div className="news-grid">{ownNews.map((news) => <NewsCard key={news.id} noticia={news} onOpen={openNews} />)}</div>}
        </section>
        <section className="section section--soft contributor-section" id="nuevo-aporte">
          <div className="section-heading"><div><span className="eyebrow">Aporte ciudadano</span><h2>Enviar una noticia</h2><p className="section-intro">Un editor revisará tu envío antes de hacerlo público.</p></div></div>
          {failedUploads.length > 0 && <div className="notice-box notice-box--error" role="alert"><strong>La noticia “{uploadTask.title}” ya se creó</strong> en estado PENDIENTE, pero {failedUploads.length === 1 ? 'un adjunto no pudo cargarse' : `${failedUploads.length} adjuntos no pudieron cargarse`}. Puedes reintentar sin volver a crear la noticia.
            <ul className="upload-failures">{failedUploads.map((item) => <li key={item.key}>{item.file.name}: {item.error}</li>)}</ul>
            <div className="upload-task-actions"><button type="button" className="button button--primary" disabled={uploadBusy} onClick={() => uploadRemaining(uploadTask)}>{uploadBusy ? 'Cargando adjuntos…' : 'Reintentar adjuntos pendientes'}</button><button type="button" className="button button--outline" disabled={uploadBusy} onClick={discardFailedUploads}>Continuar sin adjuntos fallidos</button></div>
          </div>}
          {uploadTask?.files.length > 0 && failedUploads.length === 0 && <div className="notice-box upload-status" role="status"><strong>Estado de archivos: “{uploadTask.title}”</strong><ul className="upload-failures">{uploadTask.files.map((item, index) => <li key={item.key}>{index + 1}/{uploadTask.files.length} · {item.file.name}: {item.status === 'done' ? 'Cargado' : item.status === 'uploading' ? 'Subiendo…' : 'En espera'}</li>)}</ul></div>}
          {uploadTask && failedUploads.length === 0 && <div className="notice-box" role="status"><strong>Noticia creada.</strong> “{uploadTask.title}” quedó registrada en estado PENDIENTE{uploadTask.files.length ? ` y se cargaron ${uploadTask.files.length} adjunto${uploadTask.files.length === 1 ? '' : 's'}.` : '.'}</div>}
          <NewsComposer categorias={categorias} categoryError={categoryError} onCreated={handleCreated} blocked={failedUploads.length > 0 || uploadBusy} />
        </section>
      </>}

      {admin && <>
        <AdminDashboard />
      <section className="section section--soft admin-section" id="revision">
        <div className="section-heading"><div><span className="eyebrow">Administración editorial</span><h2>Cola de revisión</h2><p className="section-intro">Revisa el contenido y los medios antes de publicar o rechazar.</p></div><span className="queue-count">{pendingNews.length} pendientes</span></div>
        {pendingNews.length === 0 ? <div className="notice-box">No hay noticias pendientes de revisión.</div> : <div className="news-grid">{pendingNews.map((news) => <NewsCard key={news.id} noticia={news} onOpen={openNews} showAuthor />)}</div>}
      </section>
      </>}

      <section className="section section--soft status-section">
        <div className="section-heading"><div><span className="eyebrow">Transparencia</span><h2>Estados de revisión</h2></div></div>
        <div className="status-panel">{availableStates.map(([state, description]) => <div className="status-row" key={state}><Estado>{state}</Estado><span>{description}</span></div>)}</div>
      </section>
    </main>

    <footer className="footer"><strong>EchoSena</strong><span>Información con contexto, revisión editorial y transparencia.</span></footer>

    {authMode && <AuthDialog mode={authMode} onModeChange={setAuthMode} onClose={() => setAuthMode('')} onAuthenticated={(next) => { setSession(next); setAuthMode(''); refreshNews() }} />}

    {selected && <div className="modal-backdrop" onMouseDown={(event) => { if (event.target === event.currentTarget) closeDetail() }}>
      <article className="modal detail-modal" role="dialog" aria-modal="true" aria-labelledby="detail-title">
        <button type="button" className="modal__close" onClick={closeDetail} aria-label="Cerrar detalle">×</button>
        <span className="eyebrow">Detalle de noticia</span><h2 id="detail-title">{selected.titulo}</h2>
        <div className="news-card__meta"><span className="category">{selected.categoria}</span><Estado>{selected.estado}</Estado></div>
        {detailLoading && <p role="status" className="form-hint">Actualizando detalle…</p>}
        {detailError && <p className="inline-error" role="status">{detailError}</p>}
        <p className="detail-content">{selected.contenido || selected.descripcion}</p>
        {selected.motivoRechazo && <div className="notice-box notice-box--error"><strong>Motivo del rechazo:</strong> {selected.motivoRechazo}</div>}
        <small className="detail-byline">Autor: {selected.autor} · {formatearFecha(selected.fecha)}</small>
        <MediaGallery key={`${selected.id}-${mediaRefresh}`} noticia={selected} user={user} refreshToken={mediaRefresh} onCoverChanged={() => { setMediaRefresh((value) => value + 1); refreshNews() }} />
        {admin && String(selected.estado).toUpperCase() === 'PENDIENTE' && <div className="review-actions">
          <h3>Decisión editorial</h3>
          {reviewError && <p className="inline-error" role="alert">{reviewError}</p>}
          {reviewMessage && <p className="notice-box" role="status">{reviewMessage}</p>}
          {!rejecting ? <div className="button-row"><button type="button" className="button button--primary" disabled={reviewBusy} onClick={publishNews}>{reviewBusy ? 'Guardando…' : 'Publicar noticia'}</button><button type="button" className="button button--outline button--danger" disabled={reviewBusy} onClick={() => setRejecting(true)}>Rechazar</button></div> : <form className="stack-form" onSubmit={rejectNews}><label>Motivo del rechazo (obligatorio)<textarea required minLength="1" value={rejectReason} onChange={(event) => setRejectReason(event.target.value)} rows="3" /></label><div className="button-row"><button className="button button--outline" type="button" onClick={() => setRejecting(false)}>Cancelar</button><button className="button button--primary button--danger-fill" type="submit" disabled={reviewBusy || !rejectReason.trim()}>{reviewBusy ? 'Guardando…' : 'Confirmar rechazo'}</button></div></form>}
        </div>}
        {admin && String(selected.estado).toUpperCase() !== 'PENDIENTE' && reviewMessage && <p className="notice-box" role="status">{reviewMessage}</p>}
      </article>
    </div>}
  </div>
}

export default App
