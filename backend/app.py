from flask import Flask, request, jsonify
from flask_cors import CORS
import random
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
import google.generativeai as genai
from langchain_service import initialize_rag, get_rag_service

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configure Gemini AI
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'gemini-2.0-flash-exp')

# Initialize Gemini
gemini_available = False
if GEMINI_API_KEY:
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel(GEMINI_MODEL)
        # Test connection
        test_response = model.generate_content("Hi")
        gemini_available = True
        print("✅ Gemini AI connection successful")
        
        # Initialize LangChain RAG
        try:
            initialize_rag(GEMINI_API_KEY)
            print("✅ LangChain RAG initialized")
        except Exception as e:
            print(f"⚠️  LangChain RAG initialization failed: {str(e)}")
            
    except Exception as e:
        print(f"⚠️  Gemini AI connection failed: {str(e)}")
        gemini_available = False
else:
    print("⚠️  GEMINI_API_KEY not found in environment")

# Mock Database
PRODUCTS = [
    # T-Shirts
    {'product_code': 'TS001', 'name': 'Classic White Tee', 'category': 'T-Shirts', 'stock': 45, 'sales': 128, 'is_new': False},
    {'product_code': 'TS002', 'name': 'Navy Blue Tee', 'category': 'T-Shirts', 'stock': 38, 'sales': 95, 'is_new': False},
    {'product_code': 'TS003', 'name': 'Premium Cotton Tee', 'category': 'T-Shirts', 'stock': 50, 'sales': 0, 'is_new': True},
    
    # Handbags
    {'product_code': 'HB001', 'name': 'Leather Tote Bag', 'category': 'Handbags', 'stock': 22, 'sales': 67, 'is_new': False},
    {'product_code': 'HB002', 'name': 'Crossbody Bag', 'category': 'Handbags', 'stock': 18, 'sales': 54, 'is_new': False},
    {'product_code': 'HB003', 'name': 'Designer Clutch', 'category': 'Handbags', 'stock': 30, 'sales': 0, 'is_new': True},
    
    # Shoes
    {'product_code': 'SH001', 'name': 'Running Sneakers', 'category': 'Shoes', 'stock': 35, 'sales': 112, 'is_new': False},
    {'product_code': 'SH002', 'name': 'Leather Loafers', 'category': 'Shoes', 'stock': 28, 'sales': 89, 'is_new': False},
    {'product_code': 'SH003', 'name': 'High-Top Trainers', 'category': 'Shoes', 'stock': 40, 'sales': 0, 'is_new': True},
]

TEAM_MEMBERS = {
    'sarah': {'name': 'Sarah Johnson', 'role': 'associate'},
    'alex': {'name': 'Alex Chen', 'role': 'associate'},
    'mike': {'name': 'Mike Williams', 'role': 'manager'}
}

# Task management
ASSIGNED_TASKS = []

STORE_LAYOUTS = []

@app.route('/api/stock', methods=['GET'])
def get_stock():
    return jsonify({'products': PRODUCTS})

@app.route('/api/team/members', methods=['GET'])
def get_team_members():
    return jsonify({'team_members': TEAM_MEMBERS})

@app.route('/api/insights/generate', methods=['POST'])
def generate_insight():
    data = request.json
    product_code = data.get('product_code')
    
    product = next((p for p in PRODUCTS if p['product_code'] == product_code), None)
    if not product:
        return jsonify({'error': 'Product not found'}), 404
    
    # Try LangChain RAG first
    rag = get_rag_service()
    if rag:
        try:
            rag_result = rag.generate_insight_with_rag(product)
            
            return jsonify({
                'insight': {
                    'analysis': rag_result['analysis'],
                    'recommendation': {
                        'action': rag_result['action'],
                        'reason': rag_result['reason'],
                        'expected_outcome': rag_result['outcome']
                    },
                    'historical_references': rag_result.get('historical_references', [])
                },
                'generated_at': datetime.now().isoformat(),
                'source': 'langchain-rag'
            })
        except Exception as e:
            print(f"RAG error: {str(e)}")
            # Fall through to fallback
    
    # Fallback: Try Gemini without RAG
    if gemini_available:
        try:
            prompt = f"""You are a retail merchandising expert. Analyze this product:

Product: {product['name']}
Category: {product['category']}
Current Stock: {product['stock']} units
Sales: {product['sales']} units
{'NEW ARRIVAL' if product['is_new'] else 'ESTABLISHED PRODUCT'}

Provide analysis in 2-3 sentences, then give ONE specific action and reason."""

            response = model.generate_content(prompt)
            ai_text = response.text
            
            lines = ai_text.split('\n')
            analysis = ' '.join([l for l in lines if l.strip() and not l.strip().startswith('-')])[:200]
            
            action = f"{'Feature prominently as new arrival' if product['is_new'] else 'Optimize current display positioning'}"
            reason = f"{'New products need high visibility' if product['is_new'] else 'Maintain steady sales performance'}"
            
            return jsonify({
                'insight': {
                    'analysis': analysis,
                    'recommendation': {
                        'action': action,
                        'reason': reason
                    }
                },
                'generated_at': datetime.now().isoformat(),
                'source': 'gemini-ai'
            })
        except Exception as e:
            print(f"AI generation error: {str(e)}")
    
    # Final fallback: Mock insights
    analysis = f"{product['name']} shows {'strong' if product['sales'] > 50 else 'moderate'} performance with {product['stock']} units in stock. "
    analysis += f"{'Stock levels are healthy.' if product['stock'] > 30 else 'Stock levels require attention.'}"
    
    action = f"{'Feature prominently as new arrival' if product['is_new'] else 'Maintain current display positioning'}"
    reason = f"{'New products need high visibility to drive initial sales' if product['is_new'] else 'Current placement is generating steady sales'}"
    
    return jsonify({
        'insight': {
            'analysis': analysis,
            'recommendation': {
                'action': action,
                'reason': reason
            }
        },
        'generated_at': datetime.now().isoformat(),
        'source': 'mock-data'
    })

@app.route('/api/recommendations/assign', methods=['POST'])
def assign_recommendation():
    data = request.json
    member_id = data.get('member_id')
    product_code = data.get('product_code')
    recommendation = data.get('recommendation', {})
    
    product = next((p for p in PRODUCTS if p['product_code'] == product_code), None)
    member = TEAM_MEMBERS.get(member_id)
    
    if not product or not member:
        return jsonify({'error': 'Invalid member or product'}), 404
    
    # Create detailed task with action plan
    task = {
        'id': len(ASSIGNED_TASKS) + 1,
        'assigned_to': member_id,
        'member_name': member['name'],
        'product_code': product_code,
        'product_name': product['name'],
        'category': product['category'],
        'priority': 'high' if product.get('is_new') else 'medium',
        'action': recommendation.get('action', 'Review product placement'),
        'reason': recommendation.get('reason', 'Optimize merchandising strategy'),
        'expected_outcome': recommendation.get('expected_outcome', 'Improve sales performance'),
        'current_stock': product['stock'],
        'current_sales': product['sales'],
        'status': 'pending',
        'assigned_at': datetime.now().isoformat(),
        'due_date': (datetime.now() + timedelta(days=3)).isoformat(),
        'steps': [
            f"Review current placement of {product['name']}",
            f"Implement: {recommendation.get('action', 'Adjust display')}",
            f"Monitor sales performance for 48 hours",
            f"Report results to management"
        ],
        'tools_needed': ['Display fixtures', 'Product tags', 'Signage'],
        'notes': recommendation.get('reason', '')
    }
    
    ASSIGNED_TASKS.append(task)
    
    return jsonify({
        'status': 'success',
        'message': f'Task assigned to {member["name"]}',
        'task': task
    })

@app.route('/api/tasks/<member_id>', methods=['GET'])
def get_member_tasks(member_id):
    """Get all tasks for a specific team member"""
    member_tasks = [task for task in ASSIGNED_TASKS if task['assigned_to'] == member_id]
    return jsonify({'tasks': member_tasks})

@app.route('/api/tasks', methods=['GET'])
def get_all_tasks():
    """Get all assigned tasks"""
    return jsonify({'tasks': ASSIGNED_TASKS})

@app.route('/api/layout/update', methods=['POST'])
def update_layout():
    data = request.json
    return jsonify({'status': 'success'})

@app.route('/api/layout/save', methods=['POST'])
def save_layout():
    data = request.json
    STORE_LAYOUTS.append(data)
    return jsonify({'status': 'success', 'layout_id': len(STORE_LAYOUTS)})

@app.route('/api/layout/load', methods=['GET'])
def load_layouts():
    return jsonify({'layouts': STORE_LAYOUTS})

@app.route('/api/zones', methods=['GET'])
def get_store_zones():
    """Get all store zone data for heat map visualization"""
    from store_zones import STORE_ZONES, get_traffic_flow_arrows
    
    return jsonify({
        'zones': STORE_ZONES,
        'traffic_arrows': get_traffic_flow_arrows()
    })

@app.route('/api/zones/position', methods=['POST'])
def get_zone_for_position():
    """Get which zone a canvas position belongs to"""
    from store_zones import get_zone_for_position as get_zone
    
    data = request.json
    x = data.get('x')
    y = data.get('y')
    
    zone = get_zone(x, y)
    if zone:
        return jsonify({
            'zone': zone,
            'found': True
        })
    else:
        return jsonify({
            'message': 'No zone at this position',
            'found': False
        })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
