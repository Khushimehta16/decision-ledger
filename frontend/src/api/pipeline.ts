import { apiClient } from "./client";
import type { PipelineProcessResponse } from "@/types/api";

// Matches backend/app/api/pipeline.py — POST /pipeline/process
// Takes both a tender file and a proposal file, runs the full
// evaluate -> recommend -> save-to-ledger pipeline, returns everything
// needed for all three Decision Ledger panels in one response.
export async function processDocuments(
  tenderFile: File,
  proposalFile: File
): Promise<PipelineProcessResponse> {
  const formData = new FormData();
  formData.append("tender_file", tenderFile);
  formData.append("proposal_file", proposalFile);

  const { data } = await apiClient.post<PipelineProcessResponse>(
    "/pipeline/process",
    formData,
    { headers: { "Content-Type": "multipart/form-data" } }
  );
  return data;
}
