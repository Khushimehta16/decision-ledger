import { useState, type FormEvent } from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { processDocuments } from "@/api/pipeline";
import { isAxiosError } from "axios";

export default function Dashboard() {
  const navigate = useNavigate();
  const [tenderFile, setTenderFile] = useState<File | null>(null);
  const [proposalFile, setProposalFile] = useState<File | null>(null);
  const [processing, setProcessing] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleSubmit(e: FormEvent) {
    e.preventDefault();
    if (!tenderFile || !proposalFile) return;
    setProcessing(true);
    setError(null);
    try {
      const result = await processDocuments(tenderFile, proposalFile);
      // Pass the actual tender File object through, not just the
      // result — nothing is stored server-side, so the PDF viewer on
      // the next page renders straight from this same file in-browser.
      navigate(`/documents/${result.ledger.id}`, {
        state: { result, tenderFile },
      });
    } catch (err) {
      if (isAxiosError(err) && err.response?.status === 400) {
        setError(err.response.data?.detail ?? "Couldn't process these documents.");
      } else if (isAxiosError(err) && err.request && !err.response) {
        setError("Can't reach the server. Is the backend running?");
      } else {
        setError("Something went wrong. Try again.");
      }
    } finally {
      setProcessing(false);
    }
  }

  return (
    <div className="min-h-screen bg-ink-50">
      <header className="flex h-14 items-center bg-ink-900 px-5 text-white">
        <span className="font-semibold">Decision Ledger</span>
      </header>

      <main className="mx-auto max-w-md px-5 py-10">
        <Card>
          <CardHeader>
            <CardTitle>Evaluate a proposal against a tender</CardTitle>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit} className="flex flex-col gap-4">
              <div>
                <label className="mb-1.5 block text-sm font-medium text-ink-700">
                  Tender document (PDF or DOCX)
                </label>
                <input
                  type="file"
                  accept=".pdf,.docx"
                  onChange={(e) => setTenderFile(e.target.files?.[0] ?? null)}
                  className="block w-full text-sm text-ink-700"
                  required
                />
              </div>
              <div>
                <label className="mb-1.5 block text-sm font-medium text-ink-700">
                  Proposal document (PDF or DOCX)
                </label>
                <input
                  type="file"
                  accept=".pdf,.docx"
                  onChange={(e) => setProposalFile(e.target.files?.[0] ?? null)}
                  className="block w-full text-sm text-ink-700"
                  required
                />
              </div>
              {error && <p className="text-sm text-status-risk">{error}</p>}
              <Button type="submit" disabled={processing || !tenderFile || !proposalFile}>
                {processing ? "Processing..." : "Run evaluation"}
              </Button>
            </form>
          </CardContent>
        </Card>
      </main>
    </div>
  );
}
