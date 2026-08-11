import { useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { createDecision } from "@/api/decisions";
import type { DecisionStatus } from "@/types/api";
import { isAxiosError } from "axios";

export default function DecisionPage() {
  const { proposalId } = useParams<{ proposalId: string }>();
  const navigate = useNavigate();
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<DecisionStatus | null>(null);

  async function handleDecision(status: DecisionStatus) {
    if (!proposalId) return;
    setSubmitting(true);
    setError(null);
    try {
      await createDecision(proposalId, status);
      setResult(status);
    } catch (err) {
      if (isAxiosError(err) && err.request && !err.response) {
        setError("Can't reach the server. Is the backend running?");
      } else {
        setError("Something went wrong recording this decision.");
      }
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <div className="flex min-h-screen items-center justify-center bg-ink-50 px-4">
      <Card className="w-full max-w-md">
        <CardHeader>
          <CardTitle>Record decision</CardTitle>
        </CardHeader>
        <CardContent>
          {!proposalId ? (
            <p className="text-sm text-ink-500">
              No proposal is linked yet — this page needs a proposal created first
              (tender/proposal creation isn't built into the frontend yet). 0 decisions
              can be recorded until that flow exists.
            </p>
          ) : result ? (
            <p className="text-sm text-status-ok">
              Decision recorded: <span className="font-medium capitalize">{result}</span>
            </p>
          ) : (
            <div className="flex flex-col gap-3">
              <p className="text-sm text-ink-500">Proposal: {proposalId}</p>
              <div className="flex gap-2">
                <Button onClick={() => handleDecision("accepted")} disabled={submitting}>
                  Accept
                </Button>
                <Button variant="outline" onClick={() => handleDecision("neither")} disabled={submitting}>
                  Skip
                </Button>
                <Button variant="destructive" onClick={() => handleDecision("rejected")} disabled={submitting}>
                  Reject
                </Button>
              </div>
              {error && <p className="text-sm text-status-risk">{error}</p>}
            </div>
          )}
          <Button variant="ghost" className="mt-4" onClick={() => navigate("/dashboard")}>
            Back to Dashboard
          </Button>
        </CardContent>
      </Card>
    </div>
  );
}