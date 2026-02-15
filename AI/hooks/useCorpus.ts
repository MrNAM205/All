import { useState } from "react";

export function useCorpus() {
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState([]);

  async function searchCorpus(query: string) {
    setLoading(true);

    try {
      const res = await fetch("http://localhost:3002/api/corpus", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query }),
      });

      const data = await res.json();
      setResults(data.results || []);
    } catch (err) {
      console.error("Corpus search failed:", err);
    }

    setLoading(false);
  }

  return { loading, results, searchCorpus };
}
