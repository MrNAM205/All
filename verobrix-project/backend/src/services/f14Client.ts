import axios from "axios";

export interface F14Request {
  user_input: string;
  mode?: "operator" | "developer";
}

export interface F14ResponseOperator {
  final_output: string;
}

export interface F14ResponseDeveloper {
  raw_input: string;
  intent: string;
  flags: Array<{
    type: string;
    reason: string;
    confidence: number;
  }>;
  reframed_prompt: string;
  model_output: string;
  final_output: string;
}

export class F14Client {
  private baseUrl: string;

  constructor(baseUrl = "http://localhost:5001") {
    this.baseUrl = baseUrl;
  }

  async process(
    payload: F14Request,
    developerMode = false
  ): Promise<F14ResponseOperator | F14ResponseDeveloper> {
    try {
      const response = await axios.post(
        `${this.baseUrl}/f14/process`,
        {
          user_input: payload.user_input,
          mode: developerMode ? "developer" : payload.mode || "operator",
        },
        { timeout: 15000 }
      );

      return response.data;
    } catch (err: any) {
      return {
        final_output: `[F14 error] Could not reach F14 interpreter: ${err.message}`,
      };
    }
  }
}
