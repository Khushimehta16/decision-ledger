import { useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "@/context/authContext";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { uploadDocument } from "@/api/documents";
import type { DocumentUploadResponse } from "@/types/api";
import { isAxiosError } from "axios";

export default function Dashboard() {
  const { logout } = useAuth();
  const navigate = useNavigate();
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [documents, setDocuments] = useState<DocumentUploadResponse[]>([]);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleFileChange(e: React.ChangeEvent<HTMLInputElement>) {
    const file = e.target.files?.[0];
    if (!file) return;
    setUploading(true);
    setError(null);
    try {
      const result = await uploadDocument(file);
      setDocuments((prev) => [result, ...prev]);
    } catch (err) {
      if (isAxiosError(err) && err.response?.status === 400) {
        setError(err.response.data?.detail ?? "Only PDF, DOCX, and TXT files are allowed.");
      } else {
        setError("Upload failed. Is the backend running?");
      }
    } finally {
      setUploading(false);
      if (fileInputRef.current) fileInputRef.current.value = "";
    }
  }

  return (
    <div className="min-h-screen bg-ink-50">
      <header className="flex h-14 items-center justify-between bg-ink-900 px-5 text-white">
        <span className="font-semibold">Decision Ledger</span>
        <Button variant="ghost" size="sm" className="text-white hover:bg-white/10" onClick={logout}>
          Log out
        </Button>
      </header>

      <main className="mx-auto max-w-3xl px-5 py-8">
        <div className="mb-6 flex items-center justify-between">
          <div>
            <h1 className="text-xl font-semibold text-ink-900">Documents</h1>
            {/* Zero-default: shows 0, never blank */}
            <p className="text-sm text-ink-500">{documents.length} uploaded this session</p>
          </div>
          <div>
            <input ref={fileInputRef} type="file" accept=".pdf,.docx,.txt" className="hidden" onChange={handleFileChange} />
            <Button onClick={() => fileInputRef.current?.click()} disabled={uploading}>
              {uploading ? "Uploading…" : "Upload document"}
            </Button>
          </div>
        </div>

        {error && <p className="mb-4 text-sm text-status-risk">{error}</p>}

        {documents.length === 0 ? (
          <Card>
            <CardContent className="py-12 text-center text-sm text-ink-500">
              No documents yet. Upload a tender document to extract requirements.
            </CardContent>
          </Card>
        ) : (
          <div className="grid gap-3">
            {documents.map((doc) => (
              <Card
                key={doc.document_id}
                className="cursor-pointer hover:shadow-md"
                onClick={() => navigate(`/documents/${doc.document_id}`, { state: doc })}
              >
                <CardContent className="flex items-center justify-between py-3">
                  <div>
                    <p className="text-sm font-medium text-ink-900">{doc.filename}</p>
                    <p className="text-xs text-ink-500">{doc.requirements.length} fields extracted</p>
                  </div>
                  <span className="text-xs text-ink-500">{doc.file_type}</span>
                </CardContent>
              </Card>
            ))}
          </div>
        )}
      </main>
    </div>
  );
}