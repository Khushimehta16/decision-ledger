// Mirrors backend/app/services/requirement_extractor.py and
// proposal_extractor.py — both tender requirements and proposal values
// use this same {field, value} shape.
export interface FieldValue {
  field: string;
  value: string | number;
}

// Backend's own status vocabulary (evaluation_service.py::_evaluate_field)
export type EvalStatus = "green" | "yellow" | "red";

// Our display vocabulary, used by StatusBadge/StatusDot components.
export type FieldStatus = "ok" | "review" | "risk";

export interface HistoricalEvidence {
  found: boolean;
}

export interface HistoricalRange {
  min: number;
  max: number;
}

// Matches the bbox dict produced by RequirementExtractor.extract_with_positions
// (backend/app/services/requirement_extractor.py). Coordinates are in PDF
// points, top-left origin, matching pdfplumber's convention.
export interface FieldBBox {
  x0: number;
  x1: number;
  top: number;
  bottom: number;
}

export interface EvaluationItem {
  field: string;
  required: string | number;
  proposed: string | number | null;
  status: EvalStatus;
  reason: string;
  historical_evidence: HistoricalEvidence;
  historical_range?: HistoricalRange;
  // Both null for DOCX-derived requirements, or if position-aware
  // extraction didn't run/find a match for this field.
  page: number | null;
  bbox: FieldBBox | null;
}

export type Decision = "approved" | "needs_review" | "rejected";

export interface EvaluationSummary {
  total: number;
  green: number;
  yellow: number;
  red: number;
}

// Mirrors backend/app/services/recommendation_service.py
export type RecommendationLabel = "Proceed" | "Review" | "Do not proceed" | "No recommendation";

export interface HistoricalMatch {
  value: string | number;
  outcome: "won" | "lost";
  decision: string;
  record_id: string;
}

export interface RecommendationEvidence {
  field: string;
  proposed: string | number | null;
  history_found: boolean;
  winning_values: (string | number)[];
  losing_values: (string | number)[];
  matches: HistoricalMatch[];
}

export interface Recommendation {
  recommendation: RecommendationLabel;
  reason: string;
  confidence: number;
  historical_evidence: RecommendationEvidence[];
  historical_summary: { wins: number; losses: number };
  evaluation_summary: EvaluationSummary;
}

export interface LedgerRecord {
  id: string;
  created_at: string;
  tender_id: string | null;
  proposal_id: string | null;
  decision: Decision;
  evaluation: EvaluationItem[];
  summary: EvaluationSummary;
  recommendation: Recommendation;
  reason: string;
}

// Mirrors backend/app/api/pipeline.py — POST /pipeline/process response
export interface PipelineProcessResponse {
  tender: {
    filename: string;
    requirements: FieldValue[];
  };
  proposal: {
    filename: string;
    values: FieldValue[];
  };
  evaluation: EvaluationItem[];
  decision: Decision;
  summary: EvaluationSummary;
  recommendation: Recommendation;
  ledger: LedgerRecord;
  message: string;
}

// Mirrors backend/app/schemas/company_schema.py, tender_schema.py
export interface Company {
  id: string;
  name: string;
}
export interface Tender {
  id: string;
  title: string;
  domain: string;
  company_id: string;
}
