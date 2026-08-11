// Mirrors backend/app/schemas/user_schema.py
export interface RegisterPayload {
  name: string;
  email: string;
  password: string;
}

export interface LoginPayload {
  email: string;
  password: string;
}

export interface UserResponse {
  id: number;
  name: string;
  email: string;
  role: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
}

// Mirrors backend/app/api/documents.py upload response
export interface DocumentUploadResponse {
  message: string;
  document_id: string;
  filename: string;
  file_type: string;
  text_length: number;
  requirements: ExtractedClause[];
}

export interface ExtractedClause {
  clause_number: string;
  text: string;
}

// Mirrors backend/app/schemas/company_schema.py
export interface CompanyCreate {
  name: string;
}
export interface Company {
  id: string;
  name: string;
}

// Mirrors backend/app/schemas/tender_schema.py
export interface TenderCreate {
  title: string;
  domain: string;
  company_id: string;
}
export interface Tender {
  id: string;
  title: string;
  domain: string;
  company_id: string;
}

// Mirrors backend/app/schemas/requirement_schema.py
export interface RequirementCreate {
  tender_id: string;
  field_name: string;
  quantifiable_value: Record<string, unknown>;
}
export interface Requirement {
  id: string;
  tender_id: string;
  field_name: string;
  quantifiable_value: Record<string, unknown>;
}

// Mirrors backend/app/schemas/proposal_schema.py
export interface ProposalCreate {
  applied_tender_id: string;
  field_name: string;
  proposed: Record<string, unknown>;
}
export interface Proposal {
  id: string;
  applied_tender_id: string;
  field_name: string;
  proposed: Record<string, unknown>;
}

// Mirrors backend/app/schemas/decision_schema.py
export type DecisionStatus = "accepted" | "rejected" | "neither";
export interface DecisionCreate {
  proposal_id: string;
  status: DecisionStatus;
}
export interface Decision {
  id: string;
  proposal_id: string;
  status: string;
}

// Mirrors backend/app/api/evaluate.py response shape
export type EvalStatus = "green" | "yellow" | "red";
export interface EvaluationResult {
  status: EvalStatus;
  reason: string;
}
export type EvaluationResponse = Record<string, EvaluationResult>;

// Mirrors backend/app/api/recommendations.py response
export type RecommendationLabel = "Accept" | "Review" | "Reject";
export interface RecommendationResponse {
  recommendation: RecommendationLabel;
}