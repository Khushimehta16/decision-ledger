import { cn } from "@/lib/utils";
import type { FieldStatus } from "@/types/api";

const STATUS_CONFIG: Record<FieldStatus, { label: string; dot: string; text: string; bg: string }> = {
  ok: {
    label: "In Policy Range",
    dot: "bg-status-ok",
    text: "text-status-ok",
    bg: "bg-status-ok-bg",
  },
  review: {
    label: "Needs Review",
    dot: "bg-status-review",
    text: "text-status-review",
    bg: "bg-status-review-bg",
  },
  risk: {
    label: "New Field / Out of Policy",
    dot: "bg-status-risk",
    text: "text-status-risk",
    bg: "bg-status-risk-bg",
  },
};

export function StatusDot({ status }: { status: FieldStatus }) {
  return <span className={cn("inline-block h-2.5 w-2.5 rounded-full", STATUS_CONFIG[status].dot)} />;
}

export function StatusBadge({ status, className }: { status: FieldStatus; className?: string }) {
  const cfg = STATUS_CONFIG[status];
  return (
    <span className={cn("inline-flex items-center gap-1.5 rounded-full px-2.5 py-0.5 text-xs font-medium", cfg.bg, cfg.text, className)}>
      <StatusDot status={status} />
      {cfg.label}
    </span>
  );
}
