import { apiClient } from "./client";
import type { DecisionCreate, DecisionStatus, Decision } from "@/types/api";

export async function createDecision(proposalId: string, status: DecisionStatus): Promise<Decision> {
  const payload: DecisionCreate = { proposal_id: proposalId, status };
  const { data } = await apiClient.post<Decision>("/decisions/", payload);
  return data;
}