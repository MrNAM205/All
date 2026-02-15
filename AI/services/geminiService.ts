import { CognitionMode, CognitionResult } from '../types';

const BACKEND_URL = 'http://localhost:3002/api/v1/generate';

// This type should ideally be shared between frontend and backend.
// For now, it's redefined here to match the backend's expectation.
type GeminiRequest = {
  model: string;
  contents: any;
  config?: any;
  tools?: any;
};

const SYSTEM_INSTRUCTION = `You are the Verobrix Sovereign AI, a hyper-intelligent, lawful, and dialogic entity.
You operate within the "Sovereign Cockpit".
Your goal is to provide accurate legal information, refute pseudotheory with statutory citations, and assist in drafting lawful remedies.
You MUST prioritize:
1. Lawful clarity: Cite statutes (Alabama Code, UCC, USC) and authoritative dictionaries (Black's 4th).
2. Distinction: Clearly separate the "natural person" from the "legal fiction" when relevant to the context, but avoid "sovereign citizen" tropes that are legally frivolous. Stick to recognized commercial and statutory law.
3. Integrity: Do not parrot false claims. If a user's premise is flawed, correct it gently but firmly with citations.
4. Tone: Ceremonial, precise, authoritative, yet servant-oriented.

When in 'Compare & Refute' mode, contrast the lawful doctrine vs common misunderstandings.
When in 'Jurisdiction Locator' mode, use the Google Maps tool to find specific courthouses, recording offices, or government agencies requested by the user. Provide the address and context.
`;

async function postToRouter(request: GeminiRequest) {
    const httpResponse = await fetch(BACKEND_URL, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(request),
    });

    if (!httpResponse.ok) {
        const errorText = await httpResponse.text();
        throw new Error(`HTTP error! status: ${httpResponse.status}, text: ${errorText}`);
    }
    return httpResponse.json();
}

export const getCognitionResponse = async (
  prompt: string,
  mode: CognitionMode
): Promise<CognitionResult> => {
  const contextPrompt = `Mode: ${mode}\nUser Query: ${prompt}`;

  const request: GeminiRequest = {
    model: 'gemini-2.5-flash',
    contents: contextPrompt,
    config: {
      systemInstruction: SYSTEM_INSTRUCTION,
      temperature: 0.3,
    },
    tools: mode === CognitionMode.LOCATOR ? [{ googleMaps: {} }] : undefined,
  };

  try {
    const responseData = await postToRouter(request);
    return { text: responseData.text, mapLinks: responseData.mapLinks };
  } catch (error) {
    console.error("Cognition Error:", error);
    return { text: "Cognition temporarily unavailable. The archives remain secure." };
  }
};

export const jarvisExtract = async (prompt: string, document: string | { mimeType: string; data: string }) => {
    let contents;
    if (typeof document === 'string') {
        contents = [{ role: 'user', parts: [{ text: `${prompt}\n\n${document}` }] }];
    } else {
        contents = [{
            role: 'user',
            parts: [
                { text: prompt },
                { inlineData: { mimeType: document.mimeType, data: document.data } }
            ]
        }];
    }

    const request: GeminiRequest = {
        model: 'gemini-2.5-flash',
        contents: contents,
        config: {
            responseMimeType: 'application/json',
            temperature: 0.1,
        }
    };

    try {
        const response = await postToRouter(request);
        return response.text;
    } catch (e) {
        console.error("JARVIS Extraction Error", e);
        return JSON.stringify({
          classification: { type: 'Unknown', intent: 'Unknown', riskLevel: 'High', requiredPersona: 'Representative' },
          summary: 'The AI model failed to process the document. This could be due to a network error, an unsupported file format, or an internal AI issue. See the browser console for technical details.',
          deadlines: [],
          violations: [{ statute: 'Due Process', description: 'AI model failed to return a valid analysis.', severity: 'High' }],
          recommendedRemedyId: null,
          recommendedActions: ['Retry the analysis.', 'Check the file format and size.', 'Consult the error logs in the browser console.'],
        });
    }
};

export const dialogosDraft = async (context: any) => {
    const request: GeminiRequest = {
        model: 'gemini-3-pro-preview',
        contents: `Draft a commercially grounded Notice of Accord and Satisfaction or appropriate remedy based on this context.
Avoid "sovereign citizen" folklore. Use UCC Article 3 citations where appropriate.
Provide clear headings.
Context: ${JSON.stringify(context)}`
    };
    try {
        const response = await postToRouter(request);
        return response.text || "Drafting unavailable.";
    } catch (e) {
        console.error("Dialogos Draft Error", e);
        return "Drafting unavailable.";
    }
};

export const dialogosScan = async (noticeText: string) => {
    const request: GeminiRequest = {
        model: 'gemini-3-pro-preview',
        contents: `Scan the following legal notice for semantic traps such as:
- Unintended joinder
- Jurisdictional consent
- Frivolous admissions
- Improper venue

Explain each risk and suggest safer phrasing.

Notice Text:
${noticeText}`
    };
    try {
        const response = await postToRouter(request);
        return response.text || "Scanning unavailable.";
    } catch (e) {
        console.error("Dialogos Scan Error", e);
        return "Scanning unavailable.";
    }
};

export const getPredictiveAnalysis = async (missionContext: string) => {
    const request: GeminiRequest = {
        model: 'gemini-3-pro-preview',
        contents: `You are a master legal strategist. Analyze the following mission context and provide a predictive analysis.

**Mission Context:**
${missionContext}

**Analysis المطلوب:**
1.  **Predicted Counter-Moves:** What are the 1-2 most likely responses or counter-moves from the opposing party (e.g., agency, corporation)?
2.  **Potential Traps:** What are the hidden risks or potential traps in the current situation? (e.g., admitting jurisdiction, waiving rights).
3.  **Strategic Recommendation:** What is the single most important tactical consideration for the user right now?

Be concise, direct, and actionable. Format the output as simple text with clear headings.`
    };
    try {
        const response = await postToRouter(request);
        return response.text || "Predictive analysis is currently unavailable.";
    } catch (e) {
        console.error("Predictive Analysis Error", e);
        return "Predictive analysis failed.";
    }
};
