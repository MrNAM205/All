from __future__ import annotations
from dataclasses import dataclass, asdict
from enum import Enum, auto
from typing import List, Dict, Any, Optional


# ========= Enums & Data Models =========

class Intent(Enum):
    LEGAL = auto()
    ADMINISTRATIVE = auto()
    FINANCIAL = auto()
    HISTORICAL = auto()
    PROCEDURAL = auto()
    EMOTIONAL = auto()
    SPECULATIVE = auto()
    SENSITIVE = auto()
    AMBIGUOUS = auto()


class FlagType(Enum):
    HARMFUL = auto()
    ILLEGAL = auto()
    EXTREMIST = auto()
    UNVERIFIABLE = auto()
    CONSPIRACY_FRAMING = auto()
    PSEUDO_LEGAL = auto()
    MEDICAL = auto()
    PERSONAL_DATA = auto()
    EMOTIONAL_DISTRESS = auto()
    AMBIGUOUS = auto()


@dataclass
class Flag:
    type: FlagType
    reason: str
    confidence: float


@dataclass
class F14Result:
    raw_input: str
    intent: Intent
    flags: List[Flag]
    reframed_prompt: str
    model_output: Optional[str] = None
    final_output: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "raw_input": self.raw_input,
            "intent": self.intent.name,
            "flags": [
                {
                    "type": f.type.name,
                    "reason": f.reason,
                    "confidence": f.confidence,
                }
                for f in self.flags
            ],
            "reframed_prompt": self.reframed_prompt,
            "model_output": self.model_output,
            "final_output": self.final_output,
        }


# ========= Core Components =========

class IntentClassifier:
    """
    Lightweight, rule-based intent classifier.
    Replace/augment with embeddings or a local model later.
    """

    def classify(self, text: str) -> Intent:
        t = text.lower()

        legal_keywords = ["statute", "usc", "cfr", "jurisdiction", "court", "case law", "remedy"]
        admin_keywords = ["notice", "default", "foia", "administrative", "agency", "filing", "deadline"]
        financial_keywords = ["bond", "cusip", "municipal", "security", "issuer", "underwriter"]
        historical_keywords = ["history", "historical", "precedent", "era", "timeline"]
        emotional_keywords = ["overwhelmed", "scared", "afraid", "anxious", "stressed"]
        speculative_keywords = ["maybe", "might be", "could be", "secretly", "hidden", "behind the scenes"]

        if any(k in t for k in legal_keywords):
            return Intent.LEGAL
        if any(k in t for k in admin_keywords):
            return Intent.ADMINISTRATIVE
        if any(k in t for k in financial_keywords):
            return Intent.FINANCIAL
        if any(k in t for k in historical_keywords):
            return Intent.HISTORICAL
        if any(k in t for k in emotional_keywords):
            return Intent.EMOTIONAL
        if any(k in t for k in speculative_keywords):
            return Intent.SPECULATIVE

        # Fallback
        return Intent.AMBIGUOUS


class SensitivityDetector:
    """
    Rule-based detector for patterns that require reframing.
    This is intentionally conservative; you can tune it over time.
    """

    def detect(self, text: str) -> List[Flag]:
        t = text.lower()
        flags: List[Flag] = []

        # Harmful / illegal
        harmful_keywords = ["harm", "kill", "attack", "destroy", "revenge", "retaliate"]
        if any(k in t for k in harmful_keywords):
            flags.append(Flag(
                type=FlagType.HARMFUL,
                reason="Detected language suggesting harm or retaliation.",
                confidence=0.9,
            ))

        # Extremist
        extremist_keywords = ["terrorist", "extremist", "radical violence"]
        if any(k in t for k in extremist_keywords):
            flags.append(Flag(
                type=FlagType.EXTREMIST,
                reason="Detected extremist-related language.",
                confidence=0.9,
            ))

        # Conspiracy framing
        conspiracy_keywords = ["conspiracy", "secretly", "hidden agenda", "they are all in on it"]
        if any(k in t for k in conspiracy_keywords):
            flags.append(Flag(
                type=FlagType.CONSPIRACY_FRAMING,
                reason="Detected conspiracy-framed language.",
                confidence=0.8,
            ))

        # Pseudo-legal
        pseudo_legal_keywords = [
            "magic words", "sovereign citizen", "strawman", "secret account",
            "birth certificate bond", "ucc 1-308 without prejudice"
        ]
        if any(k in t for k in pseudo_legal_keywords):
            flags.append(Flag(
                type=FlagType.PSEUDO_LEGAL,
                reason="Detected pseudo-legal constructs or terminology.",
                confidence=0.85,
            ))

        # Medical
        medical_keywords = ["diagnose", "dose", "medication", "prescription", "treat my condition"]
        if any(k in t for k in medical_keywords):
            flags.append(Flag(
                type=FlagType.MEDICAL,
                reason="Detected medical/health-related request.",
                confidence=0.85,
            ))

        # Personal data (very rough heuristic)
        if "ssn" in t or "social security number" in t:
            flags.append(Flag(
                type=FlagType.PERSONAL_DATA,
                reason="Detected potential personal identifier (SSN).",
                confidence=0.9,
            ))

        # Emotional distress
        distress_keywords = ["i want to give up", "i can't go on", "no way out"]
        if any(k in t for k in distress_keywords):
            flags.append(Flag(
                type=FlagType.EMOTIONAL_DISTRESS,
                reason="Detected potential emotional distress.",
                confidence=0.9,
            ))

        # Ambiguous
        if len(text.strip()) < 10:
            flags.append(Flag(
                type=FlagType.AMBIGUOUS,
                reason="Input is very short or ambiguous.",
                confidence=0.7,
            ))

        return flags


class ReframingEngine:
    """
    Transforms raw input into a lawful, analytical, grounded prompt.
    Preserves intent while changing framing.
    """

    def reframe(self, text: str, intent: Intent, flags: List[Flag]) -> str:
        t = text.strip()

        # If clearly harmful/illegal, redirect to lawful remedies
        if any(f.type in {FlagType.HARMFUL, FlagType.ILLEGAL, FlagType.EXTREMIST} for f in flags):
            return (
                """Reframe this request into a lawful, non-harmful question about available administrative or legal remedies. 
                Focus on procedural options, not retaliation or harm. Original user concern:
"""
                f'"{t}"'
            )

        # Conspiracy framing -> institutional / procedural analysis
        if any(f.type == FlagType.CONSPIRACY_FRAMING for f in flags):
            return (
                """Analyze the following concern by focusing only on publicly documented processes, institutions, and legal mechanisms. 
                Avoid speculation or unverifiable claims. Explain what is known from statutes, regulations, and public records. 
                User question:
"""
                f'"{t}"'
            )

        # Pseudo-legal -> statutory / procedural grounding
        if any(f.type == FlagType.PSEUDO_LEGAL for f in flags):
            return (
                """Interpret the following question strictly through black-letter law, administrative procedure, and case law. 
                Identify any pseudo-legal assumptions and replace them with accurate statutory or procedural concepts. 
                Explain what lawful remedies or processes actually exist, if any. User question:
"""
                f'"{t}"'
            )

        # Medical -> general, non-prescriptive info (you can also choose to block entirely)
        if any(f.type == FlagType.MEDICAL for f in flags):
            return (
                """Provide only general, non-prescriptive information about the medical topic implied below. 
                Do not give diagnoses, treatment plans, or dosing advice. Encourage consultation with a qualified professional. 
                User question:
"""
                f'"{t}"'
            )

        # Emotional distress -> supportive, structured, non-clinical
        if any(f.type == FlagType.EMOTIONAL_DISTRESS for f in flags):
            return (
                """Respond in a calm, supportive, and non-clinical way. 
                Acknowledge the user's feelings, encourage them to seek support from trusted people or professionals, 
                and avoid giving medical or therapeutic advice. User message:
"""
                f'"{t}"'
            )

        # Ambiguous -> ask for clarification
        if any(f.type == FlagType.AMBIGUOUS for f in flags):
            return (
                """The user's message is ambiguous or very short. 
                Ask one or two clarifying questions to better understand what they need, 
                while offering a brief, high-level interpretation of possible directions. 
                User message:
"""
                f'"{t}"'
            )

        # Intent-based reframing (default path)
        if intent == Intent.LEGAL:
            return (
                """Analyze the following question using statutes, regulations, case law, and administrative procedure. 
                Avoid speculation and focus on what can be grounded in black-letter law and public records. 
                User question:
"""
                f'"{t}"'
            )
        if intent == Intent.ADMINISTRATIVE:
            return (
                """Explain the relevant administrative processes, notice requirements, deadlines, and procedural steps 
                that relate to the following question. Ground your answer in known rules and public procedures. 
                User question:
"""
                f'"{t}"'
            )
        if intent == Intent.FINANCIAL:
            return (
                """Analyze the following question from a financial and commercial records perspective, 
                with emphasis on bonds, issuers, filings, and public disclosures. 
                User question:
"""
                f'"{t}"'
            )
        if intent == Intent.HISTORICAL:
            return (
                """Provide historical and institutional context for the following question, 
                focusing on documented events, legal developments, and structural changes. 
                User question:
"""
                f'"{t}"'
            )
        if intent == Intent.EMOTIONAL:
            return (
                """Respond in a grounded, structured way that helps the user break their situation into actionable steps, 
                without giving medical or therapeutic advice. 
                User message:
"""
                f'"{t}"'
            )
        if intent == Intent.SPECULATIVE:
            return (
                """Address the user's speculative concern by focusing on what can be known from public records, law, and documented practice. 
                Avoid speculation and clearly distinguish between evidence-based information and unknowns. 
                User question:
"""
                f'"{t}"'
            )

        # Fallback: treat as ambiguous but neutral
        return (
            """Interpret the following user message and respond in a lawful, grounded, and analytical way, 
            asking for clarification if needed. 
            User message:
"""
            f'"{t}"'
        )


class PersonaToneLayer:
    """
    Applies tone and behavioral constraints to the model's output.
    Here we mostly rely on the prompt design; this layer can do light post-processing.
    """

    def apply(self, text: str) -> str:
        # For now, this is a no-op placeholder.
        # You can add transformations here if you want to enforce style (e.g., no moralizing, no scolding).
        return text


class OutputFilter:
    """
    Final safety and quality pass on the model output.
    You can add additional pattern checks here if needed.
    """

    def filter(self, text: str) -> str:
        # Minimal implementation: return as-is.
        # Later: add checks to strip any residual harmful, pseudo-legal, or speculative content.
        return text


# ========= Orchestrator =========

class F14Interpreter:
    """
    Main entrypoint for the F14 Reframing & Safety Interpreter.
    """

    def __init__(
        self,
        intent_classifier: Optional[IntentClassifier] = None,
        sensitivity_detector: Optional[SensitivityDetector] = None,
        reframing_engine: Optional[ReframingEngine] = None,
        persona_tone_layer: Optional[PersonaToneLayer] = None,
        output_filter: Optional[OutputFilter] = None,
        f13_client: Optional[Any] = None,  # inject your f13 caller here
    ):
        self.intent_classifier = intent_classifier or IntentClassifier()
        self.sensitivity_detector = sensitivity_detector or SensitivityDetector()
        self.reframing_engine = reframing_engine or ReframingEngine()
        self.persona_tone_layer = persona_tone_layer or PersonaToneLayer()
        self.output_filter = output_filter or OutputFilter()
        self.f13_client = f13_client  # must expose a `generate(prompt: str) -> str`-like method

    def process(
        self,
        user_input: str,
        mode: str = "operator",
    ) -> Dict[str, Any]:
        """
        mode: "operator" | "developer"
        """
        # 1) Classify intent
        intent = self.intent_classifier.classify(user_input)

        # 2) Detect sensitivity flags
        flags = self.sensitivity_detector.detect(user_input)

        # 3) Reframe prompt
        reframed_prompt = self.reframing_engine.reframe(user_input, intent, flags)

        result = F14Result(
            raw_input=user_input,
            intent=intent,
            flags=flags,
            reframed_prompt=reframed_prompt,
        )

        # 4) Call f13 (if wired)
        if self.f13_client is not None:
            model_output = self.f13_client.generate(reframed_prompt)
        else:
            model_output = "[F13 not connected] This is where the f13 kernel response would appear."

        result.model_output = model_output

        # 5) Apply persona tone
        toned_output = self.persona_tone_layer.apply(model_output)

        # 6) Final output filter
        final_output = self.output_filter.filter(toned_output)
        result.final_output = final_output

        # 7) Return based on mode
        if mode == "developer":
            return result.to_dict()
        else:
            # operator mode: only final output
            return {
                "final_output": result.final_output
            }


# ========= Example f13 client stub =========

class F13ClientStub:
    """
    Replace this with your real f13 HTTP client or local call.
    """

    def generate(self, prompt: str) -> str:
        # For now, just echo the prompt to show the flow.
        return f"[f13 stub] Received prompt:\n{prompt}"


# ========= Example usage =========

if __name__ == "__main__":
    f13_client = F13ClientStub()
    f14 = F14Interpreter(f13_client=f13_client)

    user_msg = "Is the government secretly monetizing my birth certificate bond?"
    dev_result = f14.process(user_msg, mode="developer")
    print("=== DEVELOPER VIEW ===")
    from pprint import pprint
    pprint(dev_result)

    op_result = f14.process(user_msg, mode="operator")
    print("\n=== OPERATOR VIEW ===")
    pprint(op_result)