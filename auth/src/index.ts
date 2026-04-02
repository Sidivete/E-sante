import 'reflect-metadata'
import { Hono } from 'hono'
import { initDatabase } from './config/database'
import { authRoutes } from './routes/auth.routes'
import { proxyMiddleware } from './middlewares/proxy.middleware'

const app = new Hono()

// ── Démarrage ────────────────────────────────────────────────────
await initDatabase()

// ── Routes publiques Auth ─────────────────────────────────────────
app.route('/auth', authRoutes)

// ── Proxy vers Health (routes privées, JWT obligatoire) ───────────
app.all('/patients/*', proxyMiddleware)

// ── Santé du service ─────────────────────────────────────────────
app.get('/health', (c) => c.json({ status: 'ok', service: 'auth' }))

export default {
  port: Number(process.env.PORT) || 3000,
  fetch: app.fetch,
}
