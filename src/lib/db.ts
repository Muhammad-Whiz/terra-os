import { PrismaClient } from "@prisma/client";

const globalForPrisma = globalThis as unknown as {
  prisma: PrismaClient | undefined;
};

/**
 * Database availability guard.
 *
 * Local/sandbox: SQLite via DATABASE_URL (.env).
 * Production (Vercel): set DATABASE_URL to Supabase PostgreSQL; until it is
 * configured, `dbAvailable` is false and every API route returns a clear
 * configuration message instead of crashing (graceful fallback rule §1).
 * Content surfaces never depend on the database.
 */
export const dbAvailable = !!process.env.DATABASE_URL;

export const db: PrismaClient | (PrismaClient & { __disabled?: true }) | null = dbAvailable
  ? globalForPrisma.prisma ??
    new PrismaClient({
      log: process.env.NODE_ENV === "development" ? ["error"] : ["error"],
    })
  : null;

if (db && process.env.NODE_ENV !== "production") globalForPrisma.prisma = db;
