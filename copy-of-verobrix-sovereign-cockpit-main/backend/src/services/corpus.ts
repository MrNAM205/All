import axios from "axios";

export interface CorpusResult {
  file: string;
  chunk_id: number;
  score: number;
  text: string;
}

export async function queryCorpus(query: string): Promise<CorpusResult[]> {
  try {
    const response = await axios.post("http://localhost:5000/rag_query", {
      query,
    });

    return response.data.results || [];
  } catch (err) {
    console.error("Corpus query failed:", err);
    return [];
  }
}
