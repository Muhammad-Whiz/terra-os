import "server-only";
import { SignJWT, jwtVerify } from "jose";
import bcrypt from "bcryptjs";
import { cookies } from "next/headers";
import { db } from "@/lib/db";
import type { User } from "@prisma/client";

const SESSION_COOKIE = "terra_session";
const encoder = new TextEncoder();

function secret(): Uint8Array {
  const s = process.env.AUTH_SECRET || "terra-os-dev-secret-change-me-in-production";
  return encoder.encode(s);
}

export type SessionPayload = {
  uid: string;
  email: string;
  role: string;
  name: string;
};

export async function hashPassword(pw: string): Promise<string> {
  return bcrypt.hash(pw, 12);
}

export async function verifyPassword(pw: string, hash: string): Promise<boolean> {
  return bcrypt.compare(pw, hash);
}

export async function createSession(user: Pick<User, "id" | "email" | "role" | "name">) {
  const token = await new SignJWT({ uid: user.id, email: user.email, role: user.role, name: user.name })
    .setProtectedHeader({ alg: "HS256" })
    .setIssuedAt()
    .setExpirationTime("30d")
    .sign(secret());
  const jar = await cookies();
  jar.set(SESSION_COOKIE, token, {
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
    path: "/",
    maxAge: 60 * 60 * 24 * 30,
  });
}

export async function destroySession() {
  const jar = await cookies();
  jar.delete(SESSION_COOKIE);
}

export async function getSession(): Promise<SessionPayload | null> {
  try {
    const jar = await cookies();
    const token = jar.get(SESSION_COOKIE)?.value;
    if (!token) return null;
    const { payload } = await jwtVerify(token, secret());
    return { uid: payload.uid as string, email: payload.email as string, role: payload.role as string, name: payload.name as string };
  } catch {
    return null;
  }
}

export async function currentUser() {
  const session = await getSession();
  if (!session) return null;
  return db.user.findUnique({
    where: { id: session.uid },
    include: { profile: true, preferences: true },
  });
}

export async function requireUser(): Promise<NonNullable<Awaited<ReturnType<typeof currentUser>>>> {
  const user = await currentUser();
  if (!user) throw new AuthError("UNAUTHENTICATED");
  return user;
}

export async function requireRole(roles: string[]): Promise<NonNullable<Awaited<ReturnType<typeof currentUser>>>> {
  const user = await requireUser();
  if (!roles.includes(user.role)) throw new AuthError("FORBIDDEN");
  return user;
}

export class AuthError extends Error {}
