
from backend.gemini_client import ask_gemini


def analyze_requirements(
    user_input,
    jurisdiction="India",
    industry="General / Cross-industry"
):

    prompt = f"""
You are the Requirement Analysis Agent of LexForge,
an AI-powered regulatory compliance assistant.

Analyze the user's software feature description using
the selected jurisdiction and industry.

SELECTED JURISDICTION:
{jurisdiction}

SELECTED INDUSTRY:
{industry}

USER DESCRIPTION:
{user_input}

Extract the following information:

1. Application type
2. Main features
3. Types of data collected
4. Users involved
5. Selected jurisdiction and any additional countries explicitly
   mentioned by the user
6. Data processing activities
7. Potential legal and regulatory areas to investigate
8. Relevant industry standards and technical security standards
9. Missing information that could affect regulatory applicability

IMPORTANT INSTRUCTIONS:

- Treat the selected jurisdiction as the primary jurisdiction
  for the initial analysis.
- Do not mark the selected jurisdiction as "Not specified".
- Do not assume that the application operates in other countries.
- Do not automatically claim that GDPR, CCPA, or other foreign
  laws apply.
- Mention foreign laws only as potential considerations when
  the user explicitly identifies relevant countries, users,
  operations, or territorial connections.
- Distinguish legislation and regulations from industry
  standards such as PCI DSS.
- PCI DSS is an industry security standard, not legislation.
- Do not claim that a standard is legally mandatory unless
  its applicability is established.
- Do not invent application features, data types, users,
  jurisdictions, or legal obligations.
- Clearly mark missing information as "Not specified".
- Identify legal areas to investigate, not confirmed legal
  obligations. Those must be established by the Legal Research
  Agent using retrieved legal evidence.

Return a clear, structured report with the nine sections above.
"""

    result = ask_gemini(prompt)

    return result
