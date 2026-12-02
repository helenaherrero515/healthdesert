import Link from "next/link";
import { notFound } from "next/navigation";

const API = process.env.NEXT_PUBLIC_API_URL;

type Profile = {
  psgc: string;
  name: string | null;
  population: number | null;
  scores: {
    need: number | null;
    supply: number | null;
    mismatch: number | null;
    mismatch_class: string | null;
    resilience: number | null;
  };
  contributions: Record<string, number>;
  data_quality: { score: number | null; confidence: number | null };
  versions: { run_id: string; model_version: string; data_version: string; generated_at: string };
};

const fmt = (v: number | null) => (v == null ? "—" : Math.round(v).toString());

export default async function MunicipalityPage({ params }: { params: Promise<{ psgc: string }> }) {
  const { psgc } = await params;
  const res = await fetch(`${API}/api/v1/municipalities/${psgc}/scores`, { cache: "no-store" });
  if (res.status === 404) notFound();
  if (!res.ok) throw new Error(`API error ${res.status}`);
  const m: Profile = await res.json();

  const contributions = Object.entries(m.contributions).sort((a, b) => b[1] - a[1]);
  const maxContribution = Math.max(1, ...contributions.map(([, v]) => v));

  return (
    <main>
      <p>
        <Link href="/">← National map</Link>
      </p>
      <h1>{m.name ?? m.psgc}</h1>
      <p className="disclaimer">
        PSGC {m.psgc} · Population {m.population?.toLocaleString() ?? "unknown"}
      </p>

      <h2>{m.scores.mismatch_class ?? "Insufficient data to classify"}</h2>
      <div className="cards">
        <div className="card">Mismatch<strong>{fmt(m.scores.mismatch)}/100</strong></div>
        <div className="card">Need<strong>{fmt(m.scores.need)}</strong></div>
        <div className="card">Supply<strong>{fmt(m.scores.supply)}</strong></div>
        <div className="card">Resilience<strong>{fmt(m.scores.resilience)}</strong></div>
        <div className="card">Data confidence<strong>{fmt(m.data_quality.confidence)}%</strong></div>
      </div>

      <h2>Why is this area scored this way?</h2>
      {contributions.length === 0 ? (
        <p className="disclaimer">No indicator breakdown is available for this area.</p>
      ) : (
        <ul style={{ listStyle: "none", padding: 0 }}>
          {contributions.map(([name, value]) => (
            <li key={name} style={{ marginBottom: 8 }}>
              {name.replaceAll("_", " ")} ({value.toFixed(1)})
              <div className="bar" style={{ width: `${(value / maxContribution) * 100}%` }} />
            </li>
          ))}
        </ul>
      )}

      <p className="disclaimer">
        HealthDesert PH analytical estimate, not an official DOH classification. Model{" "}
        {m.versions.model_version}, data {m.versions.data_version}, run {m.versions.run_id} (
        {m.versions.generated_at}).
      </p>
    </main>
  );
}
