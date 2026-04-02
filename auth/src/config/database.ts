import { DataSource } from 'typeorm'
import { User } from '../entities/User'

// DataSource = la connexion à la base de données MariaDB via TypeORM
export const AppDataSource = new DataSource({
  type: 'mysql',
  host: process.env.DB_HOST || 'localhost',
  port: Number(process.env.DB_PORT) || 3306,
  database: process.env.DB_NAME || 'auth_db',
  username: process.env.DB_USER || 'auth_user',
  password: process.env.DB_PASSWORD || 'auth_pass',
  entities: [User],
  // synchronize: true → TypeORM crée/met à jour les tables automatiquement
  // À désactiver en production (utiliser des migrations à la place)
  synchronize: true,
})

export async function initDatabase(): Promise<void> {
  try {
    await AppDataSource.initialize()
    console.log('✅ Connexion MariaDB établie')
  } catch (error) {
    console.error('❌ Erreur connexion MariaDB :', error)
    process.exit(1)
  }
}