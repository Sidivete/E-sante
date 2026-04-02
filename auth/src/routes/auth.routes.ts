import { Hono } from 'hono'
import { register, login, refresh } from '../controllers/auth.controller'

export const authRoutes = new Hono()

// Ces 3 routes sont PUBLIQUES (pas besoin de token JWT)
authRoutes.post('/register', register)  // POST /auth/register
authRoutes.post('/login', login)        // POST /auth/login
authRoutes.post('/refresh', refresh)    // POST /auth/refresh