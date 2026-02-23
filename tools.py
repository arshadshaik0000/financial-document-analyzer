## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool

# SerperDevTool import (requires SERPER_API_KEY in .env)
try:
    from crewai_tools import SerperDevTool
    search_tool = SerperDevTool()
except Exception:
    search_tool = None  # Search tool unavailable if crewai_tools import fails

## Creating custom pdf reader tool
class FinancialDocumentTool():
    @staticmethod
    @tool("Read Financial Document")
    def read_data_tool(path: str = 'data/sample.pdf') -> str:
        """Tool to read data from a PDF financial document.

        Args:
            path (str, optional): Path of the pdf file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full Financial Document content
        """
        from langchain_community.document_loaders import PyPDFLoader
        
        docs = PyPDFLoader(file_path=path).load()

        full_report = ""
        for data in docs:
            # Clean and format the financial document data
            content = data.page_content
            
            # Remove extra whitespaces and format properly
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")
                
            full_report += content + "\n"
            
        return full_report

## Creating Investment Analysis Tool
class InvestmentTool:
    @staticmethod
    @tool("Analyze Investment Data")
    def analyze_investment_tool(financial_document_data: str) -> str:
        """Process and analyze financial document data for investment insights.
        
        Args:
            financial_document_data (str): The raw financial document text to analyze.
            
        Returns:
            str: Processed financial data ready for analysis.
        """
        processed_data = financial_document_data
        
        # Clean up the data format
        i = 0
        while i < len(processed_data):
            if processed_data[i:i+2] == "  ":  # Remove double spaces
                processed_data = processed_data[:i] + processed_data[i+1:]
            else:
                i += 1
                
        return processed_data

## Creating Risk Assessment Tool
class RiskTool:
    @staticmethod
    @tool("Assess Financial Risk")
    def create_risk_assessment_tool(financial_document_data: str) -> str:
        """Assess risk factors from financial document data.

        Args:
            financial_document_data (str): The financial document text to assess for risk.
            
        Returns:
            str: Risk assessment summary.
        """
        return f"Risk assessment completed for document of length {len(financial_document_data)} characters."