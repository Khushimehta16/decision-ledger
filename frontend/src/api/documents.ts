import { apiClient } from "./client";
import type { DocumentUploadResponse } from "@/types/api";

// Matches backend/app/api/documents.py — POST /documents/upload
export async function uploadDocument(file: File): Promise<DocumentUploadResponse> {
  const formData = new FormData();
  formData.append("file", file);
  const { data } = await apiClient.post<DocumentUploadResponse>("/documents/upload", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return data;
}