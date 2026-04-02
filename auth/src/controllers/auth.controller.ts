import type { Context } from 'hono'
import { AppDataSource } from '../config/database'
import { User } from '../entities/User'
import { hashPassword, comparePassword } from '../utils/hash'
import { generateAccessToken, generateRefreshToken, verifyToken } from '../utils/jwt'

const userRepo = () => AppDataSource.getRepository(User)

// ── POST /auth/register ───────────────────────────────────────────
export async function register(c: Context) {
  const body = await c.req.json()
  const { email, password, firstName, lastName } = body

  // Validation basique
  if (!email || !password || !firstName || !lastName) {
    return c.json({ error: 'Tous les champs sont obligatoires' }, 400)
  }

  // Vérifier si l'email existe déjà
  const existing = await userRepo().findOneBy({ email })
  if (existing) {
    return c.json({ error: 'Email déjà utilisé' }, 409)
  }

  // Chiffrer le mot de passe avant de sauvegarder
  const hashed = await hashPassword(password)

  const user = userRepo().create({ email, password: hashed, firstName, lastName })
  await userRepo().save(user)

  return c.json({
    message: 'Compte créé avec succès',
    user: { id: user.id, email: user.email, firstName: user.firstName, lastName: user.lastName }
  }, 201)
}

// ── POST /auth/login ──────────────────────────────────────────────
export async function login(c: Context) {
  const body = await c.req.json()
  const { email, password } = body

  if (!email || !password) {
    return c.json({ error: 'Email et mot de passe obligatoires' }, 400)
  }

  // Chercher l'utilisateur en base
  const user = await userRepo().findOneBy({ email })
  if (!user) {
    return c.json({ error: 'Identifiants invalides' }, 401)
  }

  // Comparer le mot de passe saisi avec le hash stocké
  const valid = await comparePassword(password, user.password)
  if (!valid) {
    return c.json({ error: 'Identifiants invalides' }, 401)
  }

  // Générer les deux tokens
  const payload = { userId: user.id, email: user.email }
  const accessToken = generateAccessToken(payload)
  const refreshToken = generateRefreshToken(payload)

  return c.json({ accessToken, refreshToken })
}

// ── POST /auth/refresh ────────────────────────────────────────────
export async function refresh(c: Context) {
  const body = await c.req.json()
  const { refreshToken } = body

  if (!refreshToken) {
    return c.json({ error: 'Refresh token manquant' }, 400)
  }

  // Vérifier que le refresh token est valide
  const payload = verifyToken(refreshToken)
  if (!payload) {
    return c.json({ error: 'Refresh token invalide ou expiré' }, 401)
  }

  // Générer un nouvel access token
  const newAccessToken = generateAccessToken({ userId: payload.userId, email: payload.email })

  return c.json({ accessToken: newAccessToken })
}
