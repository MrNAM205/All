// F13 Autonomous Agent Mode
// backend/src/routes/agent.ts

import express from "express";
import { agentLoop } from "../agent/loop";
import { setAutonomyLevel, getAutonomyLevel, AutonomyLevel } from "../agent/governance";

const router = express.Router();

// Start the agent loop
router.post("/agent/start", (req, res) => {
  agentLoop.start();
  res.json({ message: "Agent loop started." });
});

// Stop the agent loop
router.post("/agent/stop", (req, res) => {
  agentLoop.stop();
  res.json({ message: "Agent loop stopped." });
});

// Get the agent loop status
router.get("/agent/status", (req, res) => {
  res.json(agentLoop.getStatus());
});

// Get the current autonomy level
router.get("/agent/autonomy", (req, res) => {
  res.json({ level: getAutonomyLevel() });
});

// Set the autonomy level
router.post("/agent/autonomy", (req, res) => {
  const { level } = req.body as { level: AutonomyLevel };
  if (level !== undefined && level >= 0 && level <= 3) {
    setAutonomyLevel(level);
    res.json({ message: `Autonomy level set to ${level}.` });
  } else {
    res.status(400).json({ error: "Invalid autonomy level provided. Must be between 0 and 3." });
  }
});

export default router;