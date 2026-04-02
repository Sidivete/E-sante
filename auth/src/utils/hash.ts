import bcrypt from 'bcryptjs'

const SALT_ROUNDS = 10

// Chiffre le mot de passe avant de le stocker en base
export async function hashPassword(password: string): Promise<string> {
  return bcrypt.hash(password, SALT_ROUNDS)
}

// Compare le mot de passe saisi avec le hash stocké en base
export async function comparePassword(password: string, hash: string): Promise<boolean> {
  return bcrypt.compare(password, hash)
}
