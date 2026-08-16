import { useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import { Document, Page, pdfjs } from "react-pdf";
import "react-pdf/dist/Page/AnnotationLayer.css";
import "react-pdf/dist/Page/TextLayer.css";

// Loaded from CDN rather than bundled — avoids Vite worker-config
// headaches for a single-purpose viewer like this one.
pdfjs.GlobalWorkerOptions.workerSrc = `https://unpkg.com/pdfjs-dist@${pdfjs.version}/build/pdf.worker.min.mjs`;
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Table, TableHeader, TableBody, TableRow, TableHead, TableCell } from "@/components/ui/table";
import { StatusBadge, StatusDot } from "@/components/ui/status-badge";
import type { PipelineProcessResponse, EvalStatus, FieldStatus, RecommendationEvidence } from "@/types/api";

interface LedgerNavState {
  result: PipelineProcessResponse;
  tenderFile: File;
}

function toFieldStatus(status: EvalStatus): FieldStatus {
  if (status === "green") return "ok";
  if (status === "yellow") return "review";
  return "risk";
}

function formatFieldName(field: string) {
  return field.replace(/_/g, " ");
}

function evidenceFor(
  field: string,
  evidence: RecommendationEvidence[]
): RecommendationEvidence | null {
  return evidence.find((e) => e.field === field) ?? null;
}

const PDF_RENDER_WIDTH = 640;

export default function DecisionLedger() {
  const location = useLocation();
  const navigate = useNavigate();
  const navState = location.state as LedgerNavState | undefined;
  const result = navState?.result;
  const tenderFile = navState?.tenderFile;

  const [search, setSearch] = useState("");
  const [selectedField, setSelectedField] = useState<string | null>(
    result?.evaluation[0]?.field ?? null
  );
  // Scale factor between the PDF's native point-space and our rendered
  // pixel width, captured once the page finishes loading. Needed to
  // position the highlight box correctly on top of the rendered PDF.
  const [pageScale, setPageScale] = useState<number>(1);

  if (!result) {
    return (
      <div className="flex min-h-screen flex-col items-center justify-center gap-3 bg-ink-50">
        <p className="text-sm text-ink-500">No evaluation data. Upload a tender and proposal first.</p>
        <Button onClick={() => navigate("/dashboard")}>Back to Dashboard</Button>
      </div>
    );
  }

  const filteredEvaluation = result.evaluation.filter((item) =>
    formatFieldName(item.field).toLowerCase().includes(search.toLowerCase())
  );

  const selected = result.evaluation.find((e) => e.field === selectedField) ?? null;
  const selectedEvidence = selected
    ? evidenceFor(selected.field, result.recommendation.historical_evidence)
    : null;

  const overallStatus: FieldStatus =
    result.decision === "approved" ? "ok" : result.decision === "needs_review" ? "review" : "risk";

  const isPdf = tenderFile?.type === "application/pdf";

  function handlePageLoadSuccess(page: { originalWidth: number }) {
    setPageScale(PDF_RENDER_WIDTH / page.originalWidth);
  }

  return (
    <div className="flex h-screen flex-col bg-ink-50">
      <header className="flex h-14 items-center justify-between bg-ink-900 px-5 text-white">
        <span className="font-semibold">
          {result.tender.filename} vs {result.proposal.filename}
        </span>
        <Button variant="ghost" size="sm" className="text-white hover:bg-white/10" onClick={() => navigate("/dashboard")}>
          New evaluation
        </Button>
      </header>

      <div className="grid flex-1 grid-cols-[300px_1fr_360px] overflow-hidden">
        {/* Left: Extracted Fields */}
        <div className="flex flex-col border-r border-ink-100 bg-white">
          <div className="border-b border-ink-100 p-3">
            <h2 className="mb-2 text-sm font-semibold text-ink-900">Extracted Fields</h2>
            <Input
              placeholder="Search fields..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />
          </div>
          <div className="flex-1 overflow-auto">
            {filteredEvaluation.length === 0 ? (
              <p className="p-3 text-sm text-ink-500">No matching fields.</p>
            ) : (
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>S.No</TableHead>
                    <TableHead>Field</TableHead>
                    <TableHead>Page</TableHead>
                    <TableHead></TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {filteredEvaluation.map((item, index) => (
                    <TableRow
                      key={item.field}
                      className={`cursor-pointer ${selectedField === item.field ? "bg-accent-bg" : ""}`}
                      onClick={() => setSelectedField(item.field)}
                    >
                      <TableCell className="text-ink-500">{index + 1}</TableCell>
                      <TableCell className="capitalize text-ink-900">{formatFieldName(item.field)}</TableCell>
                      {/* Zero-default: shows 0 rather than blank when no
                          page was recovered (DOCX, or extraction miss) */}
                      <TableCell className="text-ink-500">{item.page ?? 0}</TableCell>
                      <TableCell>
                        <StatusDot status={toFieldStatus(item.status)} />
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            )}
          </div>
          <div className="border-t border-ink-100 p-3 text-xs text-ink-500">
            Total Fields: {result.summary.total}
          </div>
        </div>

        {/* Center: Real PDF viewer with highlight */}
        <div className="overflow-auto bg-ink-100 p-6">
          {!tenderFile ? (
            <Card className="mx-auto max-w-2xl">
              <CardContent className="p-8 text-sm text-ink-500">
                Document preview isn't available — this evaluation was opened without the
                original file in hand (e.g. after a page refresh).
              </CardContent>
            </Card>
          ) : !isPdf ? (
            <Card className="mx-auto max-w-2xl">
              <CardContent className="p-8">
                <h3 className="mb-2 text-base font-semibold text-ink-900 capitalize">
                  {selected ? formatFieldName(selected.field) : "No field selected"}
                </h3>
                <p className="text-sm text-ink-500">
                  This tender was a DOCX file — inline preview only supports PDF right now.
                  Showing extracted values instead.
                </p>
                {selected && (
                  <div className="mt-4 grid grid-cols-2 gap-4 text-sm">
                    <div>
                      <p className="text-ink-500">Required</p>
                      <p className="font-medium text-ink-900">{String(selected.required)}</p>
                    </div>
                    <div>
                      <p className="text-ink-500">Proposed</p>
                      <p className="font-medium text-ink-900">
                        {selected.proposed !== null ? String(selected.proposed) : "0"}
                      </p>
                    </div>
                  </div>
                )}
              </CardContent>
            </Card>
          ) : (
            <div className="mx-auto w-fit">
              <Document file={tenderFile} loading={<p className="text-sm text-ink-500">Loading PDF...</p>}>
                <div className="relative inline-block bg-white shadow-sm">
                  <Page
                    pageNumber={selected?.page ?? 1}
                    width={PDF_RENDER_WIDTH}
                    onLoadSuccess={handlePageLoadSuccess}
                  />
                  {selected?.bbox && (
                    <div
                      className="pointer-events-none absolute bg-yellow-300/50 ring-2 ring-yellow-400"
                      style={{
                        left: selected.bbox.x0 * pageScale,
                        top: selected.bbox.top * pageScale,
                        width: (selected.bbox.x1 - selected.bbox.x0) * pageScale,
                        height: (selected.bbox.bottom - selected.bbox.top) * pageScale,
                      }}
                    />
                  )}
                </div>
              </Document>
              {selected && (
                <p className="mt-3 max-w-[640px] text-sm text-ink-700">{selected.reason}</p>
              )}
            </div>
          )}
        </div>

        {/* Right: Historical Data & Recommendations */}
        <div className="flex flex-col overflow-auto border-l border-ink-100 bg-white p-3">
          <h2 className="mb-3 text-sm font-semibold text-ink-900">Historical Data & Recommendations</h2>

          <div className="mb-4 flex items-center justify-between text-sm">
            <span className="text-ink-500">Overall Status</span>
            <StatusBadge status={overallStatus} />
          </div>

          <Card className="mb-4">
            <CardHeader>
              <CardTitle>Your Historical Performance</CardTitle>
            </CardHeader>
            <CardContent className="p-0">
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Field</TableHead>
                    <TableHead>Wins</TableHead>
                    <TableHead>Losses</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {result.recommendation.historical_evidence.length === 0 ? (
                    <TableRow>
                      <TableCell colSpan={3} className="text-ink-500">
                        No historical comparisons on file. 0 wins, 0 losses.
                      </TableCell>
                    </TableRow>
                  ) : (
                    result.recommendation.historical_evidence.map((ev) => (
                      <TableRow
                        key={ev.field}
                        className={selectedField === ev.field ? "bg-accent-bg" : ""}
                      >
                        <TableCell className="capitalize text-ink-900">{formatFieldName(ev.field)}</TableCell>
                        <TableCell className="text-status-ok">{ev.winning_values.length}</TableCell>
                        <TableCell className="text-status-risk">{ev.losing_values.length}</TableCell>
                      </TableRow>
                    ))
                  )}
                </TableBody>
              </Table>
            </CardContent>
          </Card>

          {selectedEvidence && (
            <Card className="mb-4">
              <CardHeader>
                <CardTitle>{formatFieldName(selectedEvidence.field)} - Detail</CardTitle>
              </CardHeader>
              <CardContent className="flex flex-col gap-2 text-sm">
                <p>
                  <span className="font-medium text-ink-900">Winning values on file: </span>
                  {selectedEvidence.winning_values.length > 0
                    ? selectedEvidence.winning_values.join(", ")
                    : "0"}
                </p>
                <p>
                  <span className="font-medium text-ink-900">Losing values on file: </span>
                  {selectedEvidence.losing_values.length > 0
                    ? selectedEvidence.losing_values.join(", ")
                    : "0"}
                </p>
              </CardContent>
            </Card>
          )}

          <Card>
            <CardHeader>
              <CardTitle>Recommended Response</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="flex flex-col gap-2 text-sm">
                <p>
                  <span className="font-medium text-ink-900">Recommendation: </span>
                  <span
                    className={
                      result.recommendation.recommendation === "Proceed"
                        ? "text-status-ok"
                        : result.recommendation.recommendation === "Review"
                        ? "text-status-review"
                        : "text-status-risk"
                    }
                  >
                    {result.recommendation.recommendation}
                  </span>
                </p>
                <p>
                  <span className="font-medium text-ink-900">Confidence: </span>
                  {result.recommendation.confidence}%
                </p>
                <p>
                  <span className="font-medium text-ink-900">Wins / Losses on file: </span>
                  {result.recommendation.historical_summary.wins} / {result.recommendation.historical_summary.losses}
                </p>
                <p className="text-ink-500">{result.recommendation.reason}</p>
                <Button className="mt-2" disabled title="Not wired up yet - pending backend endpoint">
                  Use Recommended
                </Button>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
