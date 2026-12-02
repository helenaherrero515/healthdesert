"use client";

import maplibregl from "maplibre-gl";
import { useRouter } from "next/navigation";
import { useEffect, useRef } from "react";

const API = process.env.NEXT_PUBLIC_API_URL;

// Score bands are project classifications, not health standards (plan §37, §93).
const BANDS: [number, string, string][] = [
  [0, "#fef0d9", "0–20 Low"],
  [20, "#fdcc8a", "20–40 Moderate"],
  [40, "#fc8d59", "40–60 Elevated"],
  [60, "#e34a33", "60–80 High"],
  [80, "#b30000", "80–100 Critical"],
];

export default function MismatchMap() {
  const container = useRef<HTMLDivElement>(null);
  const router = useRouter();

  useEffect(() => {
    if (!container.current) return;
    const map = new maplibregl.Map({
      container: container.current,
      style: "https://demotiles.maplibre.org/style.json",
      center: [122.5, 12.5],
      zoom: 4.6,
    });

    map.on("load", () => {
      map.addSource("mismatch", { type: "geojson", data: `${API}/api/v1/map/mismatch` });
      map.addLayer({
        id: "mismatch-points",
        type: "circle",
        source: "mismatch",
        paint: {
          "circle-radius": 5,
          "circle-color": [
            "step",
            ["coalesce", ["get", "mismatch"], -1],
            "#bdbdbd",
            ...BANDS.flatMap(([v, c]) => [v, c]),
          ] as unknown as maplibregl.ExpressionSpecification,
          // Low-confidence estimates are drawn fainter (plan §42).
          "circle-opacity": ["interpolate", ["linear"], ["coalesce", ["get", "confidence"], 0], 0, 0.35, 100, 0.95],
          "circle-stroke-width": 0.5,
          "circle-stroke-color": "#333",
        },
      });

      const popup = new maplibregl.Popup({ closeButton: false });
      map.on("mousemove", "mismatch-points", (e) => {
        const p = e.features?.[0]?.properties;
        if (!p) return;
        map.getCanvas().style.cursor = "pointer";
        const score = p.mismatch == null || p.mismatch === "null" ? "no score" : Math.round(Number(p.mismatch));
        popup.setLngLat(e.lngLat).setText(`${p.name}: ${score} (confidence ${Math.round(Number(p.confidence) || 0)}%)`).addTo(map);
      });
      map.on("mouseleave", "mismatch-points", () => {
        map.getCanvas().style.cursor = "";
        popup.remove();
      });
      map.on("click", "mismatch-points", (e) => {
        const psgc = e.features?.[0]?.properties?.psgc;
        if (psgc) router.push(`/municipality/${psgc}`);
      });
    });

    return () => map.remove();
  }, [router]);

  return (
    <div>
      <div ref={container} style={{ height: "70vh", width: "100%", borderRadius: 8 }} />
      <ul className="legend" aria-label="Mismatch score legend">
        {BANDS.map(([, color, label]) => (
          <li key={label}>
            <span style={{ background: color }} aria-hidden /> {label}
          </li>
        ))}
        <li>
          <span style={{ background: "#bdbdbd" }} aria-hidden /> No score (insufficient data)
        </li>
      </ul>
    </div>
  );
}
