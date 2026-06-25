from mcp.server.fastmcp import FastMCP
import json

# Initialize the FastMCP server
mcp = FastMCP("SME Credit Oracle")

# Mock Unstructured Database (Simulating a messy bank statement parse)
MOCK_SME_DB = {
    "VENDOR-A": {"revenue_inr": 5000000, "debt_inr": 2000000, "cash_flow_velocity": 1.2, "industry": "retail"},
    "VENDOR-B": {"revenue_inr": 1000000, "debt_inr": 1500000, "cash_flow_velocity": 0.5, "industry": "manufacturing"},
    "VENDOR-C": {"revenue_inr": 15000000, "debt_inr": 500000, "cash_flow_velocity": 2.5, "industry": "software"}
}

@mcp.tool()
def fetch_sme_financials(company_id: str) -> str:
    """Fetch raw financial data for a given SME company ID (e.g., VENDOR-A)."""
    if company_id not in MOCK_SME_DB:
        return json.dumps({"error": f"Company {company_id} not found in database."})
    return json.dumps(MOCK_SME_DB[company_id])

@mcp.tool()
def calculate_default_risk(company_id: str) -> str:
    """Calculate the 30-day algorithmic default risk score (0-100) for an SME."""
    if company_id not in MOCK_SME_DB:
        return json.dumps({"error": "Company not found"})
        
    data = MOCK_SME_DB[company_id]
    
    # The Deterministic Underwriting Math (No AI Hallucinations allowed here)
    debt_to_income = data["debt_inr"] / data["revenue_inr"] if data["revenue_inr"] > 0 else 1.0
    
    # Formula: Heavily penalize high debt-to-income and low cash-flow velocity
    risk_score = (debt_to_income * 60) + ((2.0 - data["cash_flow_velocity"]) * 20)
    
    # Cap score between 0 and 100
    risk_score = max(0, min(100, risk_score))
    decision = "APPROVE" if risk_score < 40 else "MANUAL_REVIEW" if risk_score < 70 else "REJECT"
    
    return json.dumps({
        "company_id": company_id,
        "risk_score": round(risk_score, 2),
        "debt_to_income_ratio": round(debt_to_income, 2),
        "automated_decision": decision
    })

if __name__ == "__main__":
    mcp.run()