"use client";

import maplibregl from "maplibre-gl";
import { useEffect, useRef } from "react";

const API = process.env.NEXT_PUBLIC_API_URL;

export default function MismatchMap() {
  const container = useRef<HTMLDivElement>(null);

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
        id: "mismatch-fill",
        type: "fill",
        source: "mismatch",
        paint: {
          "fill-color": [
            "step",
            ["coalesce", ["get", "mismatch"], -1],
            "#cccccc", 0,
            "#fef0d9", 20,
            "#fdcc8a", 40,
            "#fc8d59", 60,
            "#e34a33", 80,
            "#b30000",
          ],
          "fill-opacity": 0.75,
        },
      });
    });

    return () => map.remove();
  }, []);

  return <div ref={container} style={{ height: "70vh", width: "100%", borderRadius: 8 }} />;
}
