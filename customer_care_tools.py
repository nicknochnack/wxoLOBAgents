from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission
from datetime import datetime, timedelta
import random

@tool(
    name='get_case_status',
    description='Retrieves the current status and details of a customer support case by case ID',
    permission=ToolPermission.ADMIN
)
def get_case_status(case_id: str):
    """Get detailed information about a customer support case"""
    statuses = ['Open', 'In Progress', 'Pending Customer', 'Resolved', 'Closed']
    priorities = ['Low', 'Medium', 'High', 'Critical']
    categories = ['Technical Issue', 'Billing Question', 'Product Inquiry', 'Account Access', 'Feature Request']
    
    mock_data = {
        'case_id': case_id,
        'status': random.choice(statuses),
        'priority': random.choice(priorities),
        'category': random.choice(categories),
        'created_date': (datetime.now() - timedelta(days=random.randint(1, 30))).strftime('%Y-%m-%d'),
        'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'assigned_agent': f'Agent_{random.randint(100, 999)}',
        'customer_name': f'Customer_{random.randint(1000, 9999)}',
        'description': 'Customer experiencing issues with product functionality',
        'resolution_time_hours': random.randint(2, 72)
    }
    return mock_data


@tool(
    name='escalate_ticket',
    description='Escalates a customer support ticket to a higher priority level or specialized team',
    permission=ToolPermission.ADMIN
)
def escalate_ticket(case_id: str, escalation_reason: str):
    """Escalate a support ticket to management or specialized team"""
    teams = ['Technical Support L2', 'Billing Specialist', 'Product Management', 'Customer Success Manager']
    
    mock_response = {
        'case_id': case_id,
        'escalation_status': 'Success',
        'escalated_to': random.choice(teams),
        'escalation_reason': escalation_reason,
        'escalation_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'expected_response_time': f'{random.randint(1, 4)} hours',
        'escalation_id': f'ESC-{random.randint(10000, 99999)}'
    }
    return mock_response


@tool(
    name='get_customer_insights',
    description='Retrieves customer interaction history, sentiment analysis, and behavioral insights',
    permission=ToolPermission.ADMIN
)
def get_customer_insights(customer_id: str):
    """Get comprehensive insights about a customer's history and behavior"""
    sentiments = ['Positive', 'Neutral', 'Negative', 'Very Positive']
    
    mock_insights = {
        'customer_id': customer_id,
        'total_interactions': random.randint(5, 50),
        'average_sentiment': random.choice(sentiments),
        'satisfaction_score': round(random.uniform(3.0, 5.0), 1),
        'lifetime_value': f'${random.randint(500, 50000)}',
        'preferred_channel': random.choice(['Phone', 'Email', 'Chat', 'Self-Service Portal']),
        'recent_cases': random.randint(0, 5),
        'resolved_cases': random.randint(10, 45),
        'average_resolution_time': f'{random.randint(12, 48)} hours',
        'churn_risk': random.choice(['Low', 'Medium', 'High']),
        'last_interaction': (datetime.now() - timedelta(days=random.randint(1, 30))).strftime('%Y-%m-%d')
    }
    return mock_insights


@tool(
    name='get_contact_center_metrics',
    description='Retrieves real-time contact center performance metrics and KPIs',
    permission=ToolPermission.ADMIN
)
def get_contact_center_metrics(time_period: str = 'today'):
    """Get contact center performance metrics for specified time period"""
    mock_metrics = {
        'time_period': time_period,
        'total_calls': random.randint(500, 2000),
        'average_wait_time': f'{random.randint(30, 300)} seconds',
        'average_handle_time': f'{random.randint(5, 15)} minutes',
        'first_call_resolution_rate': f'{random.randint(70, 95)}%',
        'customer_satisfaction_score': round(random.uniform(4.0, 5.0), 2),
        'agent_utilization': f'{random.randint(75, 95)}%',
        'abandoned_call_rate': f'{random.randint(2, 10)}%',
        'service_level': f'{random.randint(80, 98)}%',
        'active_agents': random.randint(20, 100),
        'calls_in_queue': random.randint(0, 50)
    }
    return mock_metrics


@tool(
    name='suggest_agent_response',
    description='Provides AI-powered response suggestions for customer service agents based on case context',
    permission=ToolPermission.ADMIN
)
def suggest_agent_response(case_id: str, customer_query: str):
    """Generate suggested responses for agents to use in customer interactions"""
    suggestions = [
        "Thank you for contacting us. I understand your concern and I'm here to help resolve this issue promptly.",
        "I apologize for the inconvenience. Let me look into this matter and provide you with a solution.",
        "Based on your account history, I can offer you the following options to resolve this issue.",
        "I've reviewed your case and I'm escalating this to our specialized team for faster resolution.",
        "Your satisfaction is important to us. Let me walk you through the steps to resolve this."
    ]
    
    mock_response = {
        'case_id': case_id,
        'customer_query': customer_query,
        'suggested_responses': random.sample(suggestions, 3),
        'recommended_action': random.choice(['Escalate', 'Resolve', 'Request More Info', 'Provide Documentation']),
        'relevant_kb_articles': [f'KB-{random.randint(1000, 9999)}' for _ in range(3)],
        'estimated_resolution_time': f'{random.randint(15, 120)} minutes',
        'confidence_score': round(random.uniform(0.75, 0.99), 2)
    }
    return mock_response

# Made with Bob
