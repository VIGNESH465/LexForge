
from agents.requirement_agent import analyze_requirements
from agents.legal_research_agent import research_legal_requirements
from agents.conflict_agent import analyze_conflicts
from agents.architecture_agent import recommend_architecture
from agents.validation_agent import validate_report

from rag.retriever import search_documents


def run_lexforge(user_input, industry=None):

    print("Step 1: Analyzing requirements...")

    requirements = analyze_requirements(user_input)

    print("Step 2: Retrieving legal evidence...")

    search_query = f"{user_input}\n{requirements}"

    results = search_documents(
        search_query,
        top_k=5,
        industry=industry
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    evidence_parts = []

    for document, metadata in zip(documents, metadatas):

        evidence_parts.append(f"""
Jurisdiction: {metadata.get('jurisdiction')}
Industry: {metadata.get('industry', 'General / Not tagged')}
Document: {metadata.get('document')}
Section: {metadata.get('section')}
Page: {metadata.get('page')}
Version: {metadata.get('version')}
Legal Status: {metadata.get('legal_status')}
Source URL: {metadata.get('source_url')}

Legal Text:
{document}
""")

    legal_evidence = "\n----------------------\n".join(
        evidence_parts
    )

    if not legal_evidence:
        legal_evidence = (
            "No relevant legal evidence was retrieved. "
            "Do not invent legal requirements or citations."
        )

    print("Step 3: Researching legal requirements...")

    legal_research = research_legal_requirements(
        requirements,
        legal_evidence
    )

    print("Step 4: Analyzing potential conflicts...")

    conflicts = analyze_conflicts(
        requirements,
        legal_research
    )

    print("Step 5: Recommending technical architecture...")

    architecture = recommend_architecture(
        requirements,
        legal_research,
        conflicts,
        legal_evidence
    )

    print("Step 6: Validating the report...")

    validation = validate_report(
        legal_research,
        conflicts,
        architecture,
        legal_evidence
    )

    return {
        "industry": industry or "General / Cross-industry",
        "requirements": requirements,
        "legal_evidence": legal_evidence,
        "legal_research": legal_research,
        "conflicts": conflicts,
        "architecture": architecture,
        "validation": validation
    }
