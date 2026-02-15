import { Request, Response, NextFunction } from "express";
import { F14Client } from "../services/f14Client";

const f14 = new F14Client();

export async function f14Middleware(
  req: Request,
  res: Response,
  next: NextFunction
) {
  try {
    const userInput = req.body?.prompt || req.body?.user_input;

    if (!userInput) {
      return res.status(400).json({ error: "Missing prompt/user_input" });
    }

    // Developer mode toggle via query param or header
    const developerMode =
      req.query.dev === "true" ||
      req.headers["x-f14-dev"] === "true" ||
      false;

    const f14Result = await f14.process(
      { user_input: userInput },
      developerMode
    );

    // Attach reframed prompt to request for downstream handlers
    (req as any).f14 = f14Result;

    // Replace original prompt with reframed version
    if ("reframed_prompt" in f14Result) {
      req.body.prompt = f14Result.reframed_prompt;
    } else {
      req.body.prompt = f14Result.final_output;
    }

    next();
  } catch (err: any) {
    return res.status(500).json({
      error: "F14 middleware failure",
      details: err.message,
    });
  }
}
