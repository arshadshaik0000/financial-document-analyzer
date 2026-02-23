## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import FinancialDocumentTool

## Creating a task to help solve user's query
analyze_financial_document = Task(
    description="Thoroughly analyze the financial document to address the user's query: {query}\n\
Read the financial document using the available tools and extract key financial metrics.\n\
Provide a comprehensive analysis including revenue trends, profitability, cash flow, and balance sheet health.\n\
Identify significant financial developments, growth drivers, and areas of concern.\n\
Support your findings with specific numbers and data points from the document.\n\
Search for relevant market context and industry benchmarks to enrich your analysis.",

    expected_output="""A structured financial analysis report containing:
1. **Executive Summary**: Key financial highlights and overall assessment
2. **Revenue Analysis**: Revenue trends, growth rates, and segment breakdown
3. **Profitability Metrics**: Gross margin, operating margin, net margin analysis
4. **Balance Sheet Review**: Asset quality, debt levels, liquidity position
5. **Cash Flow Analysis**: Operating, investing, and financing cash flow trends
6. **Key Risks Identified**: Material risk factors from the financial data
7. **Sources**: References to specific data points from the document""",

    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="Based on the financial analysis, provide actionable investment recommendations for the user's query: {query}\n\
Review the financial data and analysis from the previous task.\n\
Evaluate the company's valuation relative to peers and historical averages.\n\
Assess growth potential, competitive positioning, and market opportunities.\n\
Consider macroeconomic factors and sector trends that may impact the investment thesis.\n\
Provide clear buy/hold/sell guidance with supporting rationale.",

    expected_output="""A comprehensive investment recommendation report containing:
1. **Investment Thesis**: Clear rationale for the investment recommendation
2. **Valuation Assessment**: Key valuation multiples (P/E, P/B, EV/EBITDA) with peer comparison
3. **Growth Outlook**: Revenue and earnings growth projections with supporting factors
4. **Competitive Analysis**: Company positioning within its industry
5. **Catalysts**: Upcoming events or trends that could drive value
6. **Investment Risks**: Key risks that could impact the investment case
7. **Recommendation**: Clear buy/hold/sell recommendation with target price range""",

    agent=investment_advisor,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="Conduct a thorough risk assessment based on the financial document data for the user's query: {query}\n\
Analyze the financial document for potential risk factors across market, credit, operational, and liquidity dimensions.\n\
Evaluate debt levels, coverage ratios, and financial covenant compliance.\n\
Assess sector-specific risks and macroeconomic vulnerabilities.\n\
Identify concentration risks in revenue, customers, or geographic exposure.\n\
Provide practical risk mitigation strategies and hedging recommendations.",

    expected_output="""A detailed risk assessment report containing:
1. **Risk Summary**: Overall risk rating (Low/Medium/High) with justification
2. **Market Risk**: Exposure to market volatility, interest rate changes, currency fluctuations
3. **Credit Risk**: Debt quality, coverage ratios, default probability assessment
4. **Operational Risk**: Business model vulnerabilities, supply chain risks, regulatory exposure
5. **Liquidity Risk**: Cash position adequacy, working capital trends, funding access
6. **Concentration Risk**: Revenue, customer, and geographic diversification analysis
7. **Risk Mitigation**: Specific strategies to manage identified risks""",

    agent=risk_assessor,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

    
verification = Task(
    description="Verify that the uploaded document is a valid financial document and extract key document metadata.\n\
Read the document using the available tools and check for standard financial report components.\n\
Verify the presence of income statements, balance sheets, cash flow statements, or other financial data.\n\
Extract metadata: company name, reporting period, document type (10-K, 10-Q, annual report, etc.).\n\
Flag any data quality issues, missing sections, or formatting anomalies.",

    expected_output="""A document verification report containing:
1. **Document Valid**: Yes/No — whether this is a legitimate financial document
2. **Document Type**: Classification (Annual Report, Quarterly Filing, Earnings Release, etc.)
3. **Company Name**: The entity the document pertains to
4. **Reporting Period**: The time period covered by the document
5. **Components Found**: List of financial statement components identified
6. **Data Quality Notes**: Any issues with data completeness or formatting
7. **File Path**: Path of the processed document""",

    agent=verifier,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False
)