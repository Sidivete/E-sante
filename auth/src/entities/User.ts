import {
  Entity,
  PrimaryGeneratedColumn,
  Column,
  CreateDateColumn,
  UpdateDateColumn,
} from 'typeorm'

// @Entity() → TypeORM crée la table "user" dans MariaDB
// Chaque propriété @Column() devient une colonne dans la table
@Entity('users')
export class User {

  @PrimaryGeneratedColumn('uuid')
  id: string  // ex: "550e8400-e29b-41d4-a716-446655440000"

  @Column({ unique: true })
  email: string

  // Le mot de passe est toujours stocké chiffré (jamais en clair)
  @Column()
  password: string

  @Column()
  firstName: string

  @Column()
  lastName: string

  @CreateDateColumn()
  createdAt: Date

  @UpdateDateColumn()
  updatedAt: Date
}