
from backend.gemini_client import ask_gemini


def recommend_architecture(
    requirements,
    legal_research,
    conflict_analysis,
    legal_evidence
):

    prompt = f"""
You are the Architecture Recommendation Agent of LexForge.

Recommend a practical technical architecture using the
user requirements and retrieved legal evidence.

USER REQUIREMENTS:
{requirements}

LEGAL RESEARCH:
{legal_research}

CONFLICT ANALYSIS:
{conflict_analysis}

ORIGINAL RETRIEVED LEGAL EVIDENCE:
{legal_evidence}

IMPORTANT RULES:

1. Recommend practical technical controls for the application.
2. Explain data collection, storage and processing.
3. Recommend access control, encryption and security mechanisms.
4. Suggest retention and deletion mechanisms.
5. Address cross-border data transfers only where supported
   by the retrieved legal evidence.
6. Never assume that personal data must always be hosted in India.
7. Do not invent data-localization requirements.
8. Clearly distinguish legal obligations from optional best practices.
9. If the evidence does not establish a requirement, say
   "Insufficient legal evidence to establish this requirement."
10. Do not claim that technical controls guarantee legal compliance.
11. Do not recommend violating mandatory legal obligations.

Return a structured technical architecture recommendation.

Include:
- Recommended Architecture
- Data Storage and Processing
- Security Controls
- Retention and Deletion
- Cross-Border Data Transfers
- Legal Requirements vs Best Practices
- Remaining Risks
"""

    return ask_gemini(prompt)
