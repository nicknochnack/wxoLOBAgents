from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission
from datetime import datetime, timedelta
import random

@tool(
    name='get_lead_info',
    description='Retrieves detailed information about a sales lead including contact details, engagement history, and qualification status',
    permission=ToolPermission.ADMIN
)
def get_lead_info(lead_id: str):
    """Get comprehensive information about a sales lead"""
    lead_sources = ['Website', 'Referral', 'Trade Show', 'Cold Call', 'Social Media', 'Email Campaign']
    lead_statuses = ['New', 'Contacted', 'Qualified', 'Unqualified', 'Converted']
    industries = ['Technology', 'Healthcare', 'Finance', 'Manufacturing', 'Retail', 'Education']
    
    mock_data = {
        'lead_id': lead_id,
        'company_name': f'Company_{random.randint(100, 999)}',
        'contact_name': f'Contact_{random.randint(1000, 9999)}',
        'email': f'contact{random.randint(100, 999)}@example.com',
        'phone': f'+1-555-{random.randint(1000, 9999)}',
        'lead_source': random.choice(lead_sources),
        'lead_status': random.choice(lead_statuses),
        'lead_score': random.randint(1, 100),
        'industry': random.choice(industries),
        'company_size': f'{random.randint(10, 5000)} employees',
        'estimated_budget': f'${random.randint(10000, 500000)}',
        'created_date': (datetime.now() - timedelta(days=random.randint(1, 90))).strftime('%Y-%m-%d'),
        'last_contact': (datetime.now() - timedelta(days=random.randint(1, 30))).strftime('%Y-%m-%d'),
        'engagement_level': random.choice(['Low', 'Medium', 'High']),
        'next_action': random.choice(['Schedule Demo', 'Send Proposal', 'Follow-up Call', 'Send Resources'])
    }
    return mock_data


@tool(
    name='update_opportunity',
    description='Updates the status, stage, or details of a sales opportunity in the pipeline',
    permission=ToolPermission.ADMIN
)
def update_opportunity(opportunity_id: str, stage: str, probability: int, notes: str = ''):
    """Update sales opportunity information"""
    stages = ['Prospecting', 'Qualification', 'Proposal', 'Negotiation', 'Closed Won', 'Closed Lost']
    
    if stage not in stages:
        stage = random.choice(stages)
    
    mock_response = {
        'opportunity_id': opportunity_id,
        'previous_stage': random.choice(stages[:stages.index(stage)] if stage in stages else stages),
        'current_stage': stage,
        'probability': min(max(probability, 0), 100),
        'estimated_close_date': (datetime.now() + timedelta(days=random.randint(30, 180))).strftime('%Y-%m-%d'),
        'deal_value': f'${random.randint(50000, 1000000)}',
        'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'updated_by': f'Sales_Rep_{random.randint(100, 999)}',
        'notes': notes if notes else 'Opportunity updated successfully',
        'next_steps': random.choice(['Schedule meeting', 'Send proposal', 'Negotiate terms', 'Close deal'])
    }
    return mock_response


@tool(
    name='get_sales_forecast',
    description='Generates sales forecast data including pipeline value, expected revenue, and win rate predictions',
    permission=ToolPermission.ADMIN
)
def get_sales_forecast(time_period: str = 'quarter'):
    """Get sales forecast for specified time period"""
    mock_forecast = {
        'time_period': time_period,
        'forecast_date': datetime.now().strftime('%Y-%m-%d'),
        'total_pipeline_value': f'${random.randint(1000000, 10000000):,}',
        'weighted_pipeline': f'${random.randint(500000, 5000000):,}',
        'expected_revenue': f'${random.randint(400000, 4000000):,}',
        'committed_revenue': f'${random.randint(300000, 3000000):,}',
        'best_case_scenario': f'${random.randint(600000, 6000000):,}',
        'worst_case_scenario': f'${random.randint(200000, 2000000):,}',
        'win_rate': f'{random.randint(20, 45)}%',
        'average_deal_size': f'${random.randint(50000, 200000):,}',
        'deals_in_pipeline': random.randint(50, 200),
        'expected_closed_deals': random.randint(10, 50),
        'forecast_accuracy': f'{random.randint(75, 95)}%'
    }
    return mock_forecast


@tool(
    name='get_buyer_insights',
    description='Provides insights about buyer behavior, preferences, and engagement patterns',
    permission=ToolPermission.ADMIN
)
def get_buyer_insights(buyer_id: str):
    """Get detailed buyer behavior and preference insights"""
    buying_signals = ['High', 'Medium', 'Low']
    decision_stages = ['Awareness', 'Consideration', 'Decision', 'Purchase']
    
    mock_insights = {
        'buyer_id': buyer_id,
        'company': f'Company_{random.randint(100, 999)}',
        'decision_maker': random.choice([True, False]),
        'buying_signal_strength': random.choice(buying_signals),
        'current_stage': random.choice(decision_stages),
        'engagement_score': random.randint(1, 100),
        'content_consumed': random.randint(5, 50),
        'email_open_rate': f'{random.randint(20, 80)}%',
        'website_visits': random.randint(1, 30),
        'demo_requests': random.randint(0, 3),
        'pain_points': random.sample(['Cost', 'Efficiency', 'Scalability', 'Integration', 'Support'], 3),
        'competitor_consideration': random.choice(['Yes', 'No', 'Unknown']),
        'budget_authority': random.choice(['Full', 'Partial', 'None']),
        'timeline': random.choice(['Immediate', '1-3 months', '3-6 months', '6+ months']),
        'recommended_approach': random.choice(['Aggressive follow-up', 'Nurture campaign', 'Executive engagement', 'Technical demo'])
    }
    return mock_insights


@tool(
    name='qualify_lead',
    description='Automatically qualifies a lead based on BANT criteria (Budget, Authority, Need, Timeline)',
    permission=ToolPermission.ADMIN
)
def qualify_lead(lead_id: str, budget: str, authority: str, need: str, timeline: str):
    """Qualify a lead using BANT methodology"""
    qualification_scores = {
        'budget': random.randint(1, 10),
        'authority': random.randint(1, 10),
        'need': random.randint(1, 10),
        'timeline': random.randint(1, 10)
    }
    
    total_score = sum(qualification_scores.values())
    qualification_status = 'Qualified' if total_score >= 28 else 'Needs Nurturing' if total_score >= 20 else 'Unqualified'
    
    mock_response = {
        'lead_id': lead_id,
        'qualification_status': qualification_status,
        'bant_scores': qualification_scores,
        'total_score': total_score,
        'max_score': 40,
        'qualification_percentage': f'{int((total_score/40)*100)}%',
        'budget_assessment': budget,
        'authority_assessment': authority,
        'need_assessment': need,
        'timeline_assessment': timeline,
        'recommended_action': random.choice(['Move to Sales', 'Continue Nurturing', 'Disqualify', 'Request More Info']),
        'qualified_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'next_steps': random.choice(['Schedule discovery call', 'Send pricing info', 'Assign to sales rep', 'Add to nurture campaign'])
    }
    return mock_response

# Made with Bob
