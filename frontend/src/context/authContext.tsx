import { createContext, useContext, useState, useCallback, type ReactNode } from "react";
import { loginUser, registerUser } from "@/api/auth";
import { getToken, setToken, clearToken } from "@/api/client";
import type { LoginPayload, RegisterPayload } from "@/types/api";

interface AuthContextValue {
  isAuthenticated: boolean;
  login: (payload: LoginPayload) => Promise<void>;
  register: (payload: RegisterPayload) => Promise<void>;
  logout: () => void;
}

const AuthContext = createContext<AuthContextValue | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [isAuthenticated, setIsAuthenticated] = useState<boolean>(() => !!getToken());

  const login = useCallback(async (payload: LoginPayload) => {
    const { access_token } = await loginUser(payload);
    setToken(access_token);
    setIsAuthenticated(true);
  }, []);

  const register = useCallback(async (payload: RegisterPayload) => {
    await registerUser(payload);
    // /auth/register only returns UserResponse, not a token — so we
    // log in right after to actually get a session.
    await login({ email: payload.email, password: payload.password });
  }, [login]);

  const logout = useCallback(() => {
    clearToken();
    setIsAuthenticated(false);
  }, []);

  return (
    <AuthContext.Provider value={{ isAuthenticated, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used within AuthProvider");
  return ctx;
}