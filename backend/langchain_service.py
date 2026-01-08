"""
LangChain + RAG Service for Fashion Retail Merchandising
Provides intelligent insights using historical data and vector search
"""

import os
from datetime import datetime, timedelta
from typing import Dict, List, Any
import json

from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chains import ConversationalRetrievalChain, LLMChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from langchain.schema import Document

class MerchandisingRAG:
    def __init__(self, api_key: str):
        """Initialize LangChain with Gemini and Chroma vector store"""
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=api_key,
            temperature=0.7
        )
        
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",
            google_api_key=api_key
        )
        
        # Initialize vector store for historical insights
        self.vector_store = None
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="answer"
        )
        
        # Create dummy historical data
        self._initialize_dummy_data()
    
    def _initialize_dummy_data(self):
        """Create dummy historical merchandising data for RAG"""
        
        # Historical insights and their outcomes
        historical_data = [
            {
                "product": "Navy Blue Tee",
                "category": "T-Shirts",
                "date": "2024-10-15",
                "action": "Featured prominently at entrance display with winter theme",
                "outcome": "Sold 150 units in first week, 25% above target",
                "layout": "Entrance Zone A, eye-level rack, paired with jeans",
                "season": "Fall/Winter",
                "notes": "Customer engagement high, many asked about matching items"
            },
            {
                "product": "Classic White Tee",
                "category": "T-Shirts", 
                "date": "2024-08-20",
                "action": "Placed near checkout counter as impulse buy",
                "outcome": "Steady sales, 12% conversion rate",
                "layout": "Checkout Zone C, folded display table",
                "season": "Summer",
                "notes": "Works well as add-on purchase"
            },
            {
                "product": "Leather Tote Bag",
                "category": "Handbags",
                "date": "2024-11-01",
                "action": "Window display with autumn accessories",
                "outcome": "High visibility led to 30% sales increase",
                "layout": "Window display, paired with scarves and boots",
                "season": "Fall",
                "notes": "Premium positioning justified higher price point"
            },
            {
                "product": "Running Sneakers",
                "category": "Shoes",
                "date": "2024-09-10",
                "action": "Sports section with athletic wear",
                "outcome": "Strong performance, 200 units in one month",
                "layout": "Sports Zone B, dedicated shoe wall, size display",
                "season": "Fall",
                "notes": "Customers appreciated being able to try on immediately"
            },
            {
                "product": "Crossbody Bag",
                "category": "Handbags",
                "date": "2024-07-15",
                "action": "Summer travel display near entrance",
                "outcome": "Good sales, 18% conversion, popular with tourists",
                "layout": "Entrance Zone A, travel-themed display",
                "season": "Summer",
                "notes": "Vacation season timing was perfect"
            },
            {
                "product": "Winter Boots Collection",
                "category": "Shoes",
                "date": "2024-11-20",
                "action": "Featured in heated section with winter clothing",
                "outcome": "Exceeded expectations, 35% sales increase",
                "layout": "Winter Corner, paired with coats and accessories",
                "season": "Winter",
                "notes": "In-store experience with heating made customers linger"
            }
        ]
        
        # Convert to documents for vector store
        documents = []
        for data in historical_data:
            content = f"""Product: {data['product']} ({data['category']})
Date: {data['date']}
Season: {data['season']}
Action Taken: {data['action']}
Display Location: {data['layout']}
Result: {data['outcome']}
Additional Notes: {data['notes']}"""
            
            doc = Document(
                page_content=content,
                metadata={
                    "product": data['product'],
                    "category": data['category'],
                    "season": data['season'],
                    "date": data['date']
                }
            )
            documents.append(doc)
        
        # Create vector store
        self.vector_store = Chroma.from_documents(
            documents=documents,
            embedding=self.embeddings,
            collection_name="merchandising_history"
        )
        
        print("✅ LangChain RAG initialized with historical data")
    
    def generate_insight_with_rag(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate merchandising insight using RAG - searches historical data"""
        
        try:
            # Build search query
            query = f"""
            Product category: {product_data.get('category')}
            Product type: {product_data.get('name')}
            Current stock: {product_data.get('stock')} units
            Sales history: {product_data.get('sales')} units sold
            Is new arrival: {product_data.get('is_new', False)}
            """
            
            # Search similar historical cases
            similar_docs = self.vector_store.similarity_search(query, k=3)
            
            # Build context from historical data
            historical_context = "\n\n".join([
                f"PAST CASE {i+1}:\n{doc.page_content}" 
                for i, doc in enumerate(similar_docs)
            ])
            
            # Create prompt with RAG context
            prompt = f"""You are an expert retail merchandiser analyzing a product with access to historical data.

CURRENT PRODUCT:
- Name: {product_data.get('name')}
- Category: {product_data.get('category')}
- Stock: {product_data.get('stock')} units
- Sales: {product_data.get('sales')} units
- Status: {'NEW ARRIVAL' if product_data.get('is_new') else 'ESTABLISHED'}

HISTORICAL DATA (Similar Past Cases):
{historical_context}

Based on the historical data above, provide:

1. ANALYSIS (2-3 sentences):
Analyze the current product considering what worked for similar products in the past.

2. SPECIFIC ACTION:
One clear, actionable recommendation based on proven past success.

3. REASONING:
Why this action worked before and will work now.

4. EXPECTED OUTCOME:
Predicted result based on historical performance.

Format your response as:
ANALYSIS: [your analysis]
ACTION: [specific action]
REASON: [why it will work]
OUTCOME: [expected result]
"""
            
            # Generate with LLM
            response = self.llm.predict(prompt)
            
            # Parse response
            parsed = self._parse_insight_response(response)
            
            # Add historical references
            parsed['historical_references'] = [
                {
                    'product': doc.metadata.get('product'),
                    'outcome': doc.page_content.split('Result:')[1].split('\n')[0].strip() if 'Result:' in doc.page_content else 'See details',
                    'season': doc.metadata.get('season')
                }
                for doc in similar_docs[:2]  # Top 2 most relevant
            ]
            
            return parsed
            
        except Exception as e:
            print(f"RAG error: {str(e)}")
            return self._generate_fallback_insight(product_data)
    
    def _parse_insight_response(self, response: str) -> Dict[str, Any]:
        """Parse LLM response into structured format"""
        
        lines = response.split('\n')
        analysis = ""
        action = ""
        reason = ""
        outcome = ""
        
        for line in lines:
            line = line.strip()
            if line.startswith('ANALYSIS:'):
                analysis = line.replace('ANALYSIS:', '').strip()
            elif line.startswith('ACTION:'):
                action = line.replace('ACTION:', '').strip()
            elif line.startswith('REASON:'):
                reason = line.replace('REASON:', '').strip()
            elif line.startswith('OUTCOME:'):
                outcome = line.replace('OUTCOME:', '').strip()
            elif analysis and not action:  # Continue analysis if multiline
                analysis += " " + line
            elif action and not reason:  # Continue action if multiline
                action += " " + line
            elif reason and not outcome:  # Continue reason if multiline
                reason += " " + line
            elif outcome:  # Continue outcome if multiline
                outcome += " " + line
        
        return {
            'analysis': analysis or response[:200],
            'action': action or "Review current placement",
            'reason': reason or "Based on category best practices",
            'outcome': outcome or "Expected positive impact on sales"
        }
    
    def _generate_fallback_insight(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Fallback insight if RAG fails"""
        
        is_new = product_data.get('is_new', False)
        stock = product_data.get('stock', 0)
        sales = product_data.get('sales', 0)
        
        return {
            'analysis': f"{product_data['name']} shows {'strong' if sales > 50 else 'moderate'} performance with {stock} units in stock.",
            'action': f"{'Feature prominently as new arrival' if is_new else 'Optimize current display positioning'}",
            'reason': f"{'New products need high visibility' if is_new else 'Maintain steady sales performance'}",
            'outcome': f"Expected {'18-25%' if is_new else '10-15%'} improvement in conversion",
            'historical_references': []
        }
    
    def search_similar_layouts(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """Search for similar past merchandising layouts"""
        
        if not self.vector_store:
            return []
        
        try:
            docs = self.vector_store.similarity_search(query, k=k)
            
            results = []
            for doc in docs:
                results.append({
                    'content': doc.page_content,
                    'product': doc.metadata.get('product'),
                    'category': doc.metadata.get('category'),
                    'season': doc.metadata.get('season'),
                    'date': doc.metadata.get('date')
                })
            
            return results
            
        except Exception as e:
            print(f"Search error: {str(e)}")
            return []


# Global instance
rag_service = None

def initialize_rag(api_key: str):
    """Initialize RAG service"""
    global rag_service
    rag_service = MerchandisingRAG(api_key)
    return rag_service

def get_rag_service():
    """Get RAG service instance"""
    return rag_service
