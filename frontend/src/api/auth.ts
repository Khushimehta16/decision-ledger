import { apiClient } from "./client";
import type { LoginPayload, RegisterPayload, TokenResponse, UserResponse } from "@/types/api";

// NOTE: auth_router isn't mounted in main.py yet — these will 404 until
// it's added there. Flag this to Khushi if you hit 404s on register/login.

export async function registerUser(payload: RegisterPayload): Promise<UserResponse> {
  const { data } = await apiClient.post<UserResponse>("/auth/register", payload);
  return data;
}

export async function loginUser(payload: LoginPayload): Promise<TokenResponse> {
  const { data } = await apiClient.post<TokenResponse>("/auth/login", payload);
  return data;
}