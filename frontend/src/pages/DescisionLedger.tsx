import { useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import type { DocumentUploadResponse, ExtractedClause } from "@/types/api";

export default function DecisionLedger() {
  const location = useLocation();
  const navigate = useNavigate();
  const doc = location.state as DocumentUploadResponse | undefined;

  const [search, setSearch] = useState("");
  const [selected, setSelected] = useState<ExtractedClause | null>(
    doc?.requirements[0] ?? null
  );

  // If someone lands here directly (refresh, bookmarked URL) without
  // navigation state, we have no data to show — send them back rather
  // than render a broken page.
  if (!doc) {
    return (
      <div className="flex min-h-screen flex-col items-center justify-center gap-3 bg-ink-50">
        <p className="text-sm text-ink-500">No document selected.</p>
        <Button onClick={() => navigate("/dashboard")}>Back to Dashboard</Button>
      </div>
    );
  }

  const filteredClauses = doc.requirements.filter((c) =>
    c.text.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div className="flex h-screen flex-col bg-ink-50">
      <header className="flex h-14 items-center justify-between bg-ink-900 px-5 text-white">
        <span className="font-semibold">{doc.filename}</span>
        <Button variant="ghost" size="sm" className="text-white hover:bg-white/10" onClick={() => navigate("/dashboard")}>
          Back
        </Button>
      </header>

      <div className="grid flex-1 grid-cols-[280px_1fr_320px] overflow-hidden">
        {/* Left: Extracted Fields */}
        <div className="flex flex-col border-r border-ink-100 bg-white">
          <div className="border-b border-ink-100 p-3">
            <h2 className="mb-2 text-sm font-semibold text-ink-900">Extracted Fields</h2>
            <Input placeholder="Search fields..." value={search} onChange={(e) => setSearch(e.target.value)} />
          </div>
          <div className="flex-1 overflow-auto">
            {filteredClauses.length === 0 ? (
              <p className="p-3 text-sm text-ink-500">No matching fields.</p>
            ) : (
              filteredClauses.map((clause) => (
                <button
                  key={clause.clause_number}
                  onClick={() => setSelected(clause)}
                  className={`block w-full border-b border-ink-100 p-3 text-left text-sm hover:bg-ink-50 ${
                    selected?.clause_number === clause.clause_number ? "bg-accent-bg" : ""
                  }`}
                >
                  <span className="mr-2 text-ink-500">{clause.clause_number}</span>
                  <span className="text-ink-900">{clause.text.slice(0, 60)}{clause.text.length > 60 ? "…" : ""}</span>
                </button>
              ))
            )}
          </div>
          {/* Zero-default: real count, never blank */}
          <div className="border-t border-ink-100 p-3 text-xs text-ink-500">
            Total Fields: {doc.requirements.length}
          </div>
        </div>

        {/* Center: Clause viewer */}
        <div className="overflow-auto p-6">
          <Card className="mx-auto max-w-2xl">
            <CardContent className="p-8">
              {selected ? (
                <>
                  <h3 className="mb-4 text-base font-semibold text-ink-900">
                    Clause {selected.clause_number}
                  </h3>
                  <p className="text-sm leading-relaxed text-ink-700">{selected.text}</p>
                </>
              ) : (
                <p className="text-sm text-ink-500">No clauses extracted from this document.</p>
              )}
            </CardContent>
          </Card>
        </div>

        {/* Right: Historical Data & Recommendations */}
        <div className="overflow-auto border-l border-ink-100 bg-white p-3">
          <h2 className="mb-3 text-sm font-semibold text-ink-900">Historical Data & Recommendations</h2>
          <Card>
            <CardHeader>
              <CardTitle>Status</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-ink-500">
                No historical comparison available yet — this document hasn't been linked to a
                tender or evaluated against a policy range. 0 comparable metrics on file.
              </p>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}