// backend/src/routes/agent.ts
// This route is now simplified because the old autonomous agent loop
// and governance system have been removed in favor of F14 → f13 pipeline.

import express from "express";

const router = express.Router();

// Legacy endpoints removed.
// We keep the route file so the /api/agent namespace still exists,
// but the old autonomous agent system is no longer part of the architecture.

router.get("/", (req, res) => {
  res.json({
    message:
      "Agent routes are active, but the legacy autonomous agent loop has been retired. The system now uses the F14 → f13 pipeline.",
  });
});

export default router;

