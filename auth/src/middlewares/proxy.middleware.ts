import type { Context } from 'hono'
import { verifyToken } from '../utils/jwt'

const HEALTH_API_URL = process.env.HEALTH_API_URL || 'http://health-api:8000'

// Ce middleware fait deux choses :
// 1. Vérifie que le JWT dans le header Authorization est valide
// 2. Si valide, redirige (proxy) la requête vers le service Health
export async function proxyMiddleware(c: Context) {

  // ── Étape 1 : Vérifier le token JWT ──────────────────────────────
  const authHeader = c.req.header('Authorization')

  if (!authHeader || !authHeader.startsWith('Bearer ')) {
    return c.json({ error: 'Token manquant' }, 401)
  }

  const token = authHeader.split(' ')[1]
  const payload = verifyToken(token)

  if (!payload) {
    return c.json({ error: 'Token invalide ou expiré' }, 401)
  }

  // ── Étape 2 : Proxifier la requête vers Health ────────────────────
  // On reconstruit l'URL cible : http://health-api:8000/patients/...
  const targetUrl = `${HEALTH_API_URL}${c.req.path}`

  // On récupère le body de la requête originale (si POST/PUT)
  let body: string | undefined
  const method = c.req.method
  if (method !== 'GET' && method !== 'DELETE') {
    body = await c.req.text()
  }

  // On transmet les headers + on ajoute l'identité de l'utilisateur
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    'X-User-Id': payload.userId,     // Health sait qui fait la requête
    'X-User-Email': payload.email,
  }

  // On forwarde la requête au service Health
  const response = await fetch(targetUrl, {
    method,
    headers,
    body,
  })

  // On retourne la réponse de Health telle quelle
  const data = await response.json()
  return c.json(data, response.status as any)
}
