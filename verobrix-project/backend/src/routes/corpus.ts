import express from "express";
import { queryCorpus } from "../services/corpus";

const router = express.Router();

router.post("/corpus", async (req, res) => {
  const { query } = req.body;

  if (!query) {
    return res.status(400).json({ error: "Missing query" });
  }

  const results = await queryCorpus(query);
  res.json({ results });
});

export default router;
