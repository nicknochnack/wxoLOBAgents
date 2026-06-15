from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission
from datetime import datetime, timedelta
import random

@tool(
    name='create_purchase_order',
    description='Creates a new purchase order with specified items, quantities, and supplier information',
    permission=ToolPermission.ADMIN
)
def create_purchase_order(supplier_id: str, items: str, total_amount: float):
    """Create a new purchase order"""
    po_statuses = ['Draft', 'Pending Approval', 'Approved', 'Sent to Supplier']
    payment_terms = ['Net 30', 'Net 60', 'Net 90', '2/10 Net 30', 'Due on Receipt']
    
    po_number = f'PO-{random.randint(100000, 999999)}'
    
    mock_response = {
        'po_number': po_number,
        'supplier_id': supplier_id,
        'supplier_name': f'Supplier_{random.randint(100, 999)}',
        'po_status': random.choice(po_statuses),
        'items': items,
        'total_amount': f'${total_amount:,.2f}',
        'currency': 'USD',
        'payment_terms': random.choice(payment_terms),
        'created_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'created_by': f'Buyer_{random.randint(100, 999)}',
        'delivery_date': (datetime.now() + timedelta(days=random.randint(14, 60))).strftime('%Y-%m-%d'),
        'shipping_address': f'{random.randint(100, 999)} Business St, City, State {random.randint(10000, 99999)}',
        'approval_required': random.choice([True, False]),
        'approver': f'Manager_{random.randint(100, 999)}' if random.choice([True, False]) else None,
        'notes': 'Purchase order created successfully',
        'next_action': random.choice(['Submit for approval', 'Send to supplier', 'Add more items'])
    }
    return mock_response


@tool(
    name='get_supplier_assessment',
    description='Retrieves comprehensive supplier assessment including performance, compliance, and risk evaluation',
    permission=ToolPermission.ADMIN
)
def get_supplier_assessment(supplier_id: str):
    """Get detailed supplier assessment and evaluation"""
    assessment_grades = ['A - Excellent', 'B - Good', 'C - Satisfactory', 'D - Needs Improvement', 'F - Unsatisfactory']
    compliance_statuses = ['Fully Compliant', 'Mostly Compliant', 'Partially Compliant', 'Non-Compliant']
    
    mock_assessment = {
        'supplier_id': supplier_id,
        'supplier_name': f'Supplier_{random.randint(100, 999)}',
        'assessment_date': datetime.now().strftime('%Y-%m-%d'),
        'overall_grade': random.choice(assessment_grades),
        'performance_metrics': {
            'quality_score': random.randint(70, 100),
            'delivery_performance': f'{random.randint(85, 99)}%',
            'responsiveness': random.randint(70, 100),
            'cost_competitiveness': random.randint(70, 100),
            'innovation': random.randint(60, 95)
        },
        'compliance_status': random.choice(compliance_statuses),
        'certifications': random.sample(['ISO 9001', 'ISO 14001', 'ISO 45001', 'SOC 2', 'GDPR'], random.randint(2, 4)),
        'risk_assessment': {
            'financial_risk': random.choice(['Low', 'Medium', 'High']),
            'operational_risk': random.choice(['Low', 'Medium', 'High']),
            'reputational_risk': random.choice(['Low', 'Medium', 'High']),
            'overall_risk': random.choice(['Low', 'Medium', 'High'])
        },
        'total_spend_ytd': f'${random.randint(100000, 5000000):,}',
        'contract_compliance': f'{random.randint(85, 100)}%',
        'audit_findings': random.randint(0, 5),
        'corrective_actions_pending': random.randint(0, 3),
        'recommendation': random.choice(['Continue partnership', 'Monitor closely', 'Develop improvement plan', 'Consider alternatives']),
        'next_review_date': (datetime.now() + timedelta(days=random.randint(90, 180))).strftime('%Y-%m-%d')
    }
    return mock_assessment


@tool(
    name='track_procurement_status',
    description='Tracks the status of procurement requests from requisition through payment',
    permission=ToolPermission.ADMIN
)
def track_procurement_status(requisition_id: str):
    """Track procurement workflow status"""
    workflow_stages = [
        'Requisition Created',
        'Pending Approval',
        'Approved',
        'PO Created',
        'PO Sent',
        'Goods Received',
        'Invoice Received',
        'Payment Processed'
    ]
    
    current_stage_index = random.randint(0, len(workflow_stages) - 1)
    current_stage = workflow_stages[current_stage_index]
    
    mock_status = {
        'requisition_id': requisition_id,
        'current_stage': current_stage,
        'workflow_progress': f'{int((current_stage_index + 1) / len(workflow_stages) * 100)}%',
        'stages_completed': workflow_stages[:current_stage_index + 1],
        'stages_pending': workflow_stages[current_stage_index + 1:],
        'po_number': f'PO-{random.randint(100000, 999999)}' if current_stage_index >= 3 else None,
        'requisition_date': (datetime.now() - timedelta(days=random.randint(1, 30))).strftime('%Y-%m-%d'),
        'requester': f'Employee_{random.randint(1000, 9999)}',
        'department': random.choice(['IT', 'Operations', 'Marketing', 'Finance', 'HR']),
        'total_amount': f'${random.randint(1000, 50000):,}',
        'supplier': f'Supplier_{random.randint(100, 999)}',
        'expected_delivery': (datetime.now() + timedelta(days=random.randint(7, 45))).strftime('%Y-%m-%d'),
        'approvals_required': random.randint(1, 3),
        'approvals_received': random.randint(0, 3),
        'days_in_process': random.randint(1, 30),
        'estimated_completion': (datetime.now() + timedelta(days=random.randint(5, 20))).strftime('%Y-%m-%d')
    }
    return mock_status


@tool(
    name='process_contractor_requisition',
    description='Processes requisitions for contractor services including approval workflow and budget validation',
    permission=ToolPermission.ADMIN
)
def process_contractor_requisition(contractor_name: str, service_type: str, duration_months: int, budget: float):
    """Process contractor requisition request"""
    approval_statuses = ['Pending', 'Approved', 'Rejected', 'Needs More Info']
    service_categories = ['IT Services', 'Consulting', 'Construction', 'Professional Services', 'Maintenance']
    
    requisition_id = f'CR-{random.randint(10000, 99999)}'
    
    mock_response = {
        'requisition_id': requisition_id,
        'contractor_name': contractor_name,
        'service_type': service_type if service_type in service_categories else random.choice(service_categories),
        'duration_months': duration_months,
        'budget_requested': f'${budget:,.2f}',
        'budget_available': f'${budget * random.uniform(0.8, 1.5):,.2f}',
        'budget_status': random.choice(['Within Budget', 'Over Budget', 'Requires Approval']),
        'approval_status': random.choice(approval_statuses),
        'submitted_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'submitted_by': f'Manager_{random.randint(100, 999)}',
        'department': random.choice(['IT', 'Operations', 'Marketing', 'Finance', 'HR']),
        'cost_center': f'CC-{random.randint(1000, 9999)}',
        'approvers': [f'Director_{random.randint(10, 99)}', f'VP_{random.randint(1, 9)}'],
        'compliance_check': random.choice(['Passed', 'Pending', 'Failed']),
        'background_check_required': random.choice([True, False]),
        'insurance_verified': random.choice([True, False]),
        'start_date': (datetime.now() + timedelta(days=random.randint(7, 30))).strftime('%Y-%m-%d'),
        'end_date': (datetime.now() + timedelta(days=duration_months * 30)).strftime('%Y-%m-%d'),
        'next_steps': random.choice(['Await approval', 'Complete compliance docs', 'Schedule interview', 'Issue contract'])
    }
    return mock_response


@tool(
    name='analyze_procurement_spend',
    description='Analyzes procurement spending patterns, identifies savings opportunities, and provides budget insights',
    permission=ToolPermission.ADMIN
)
def analyze_procurement_spend(time_period: str = 'quarter', category: str = 'all'):
    """Analyze procurement spending and identify optimization opportunities"""
    spend_categories = ['IT Equipment', 'Office Supplies', 'Professional Services', 'Facilities', 'Marketing', 'Travel']
    
    category_breakdown = {}
    for cat in spend_categories:
        category_breakdown[cat] = f'${random.randint(50000, 500000):,}'
    
    mock_analysis = {
        'time_period': time_period,
        'category': category,
        'analysis_date': datetime.now().strftime('%Y-%m-%d'),
        'total_spend': f'${random.randint(1000000, 10000000):,}',
        'budget_allocated': f'${random.randint(1200000, 12000000):,}',
        'budget_utilization': f'{random.randint(75, 95)}%',
        'spend_by_category': category_breakdown,
        'top_suppliers': [
            {'name': f'Supplier_{i}', 'spend': f'${random.randint(100000, 1000000):,}'}
            for i in range(1, 6)
        ],
        'savings_opportunities': {
            'contract_consolidation': f'${random.randint(50000, 200000):,}',
            'volume_discounts': f'${random.randint(30000, 150000):,}',
            'supplier_negotiation': f'${random.randint(40000, 180000):,}',
            'process_automation': f'${random.randint(20000, 100000):,}'
        },
        'total_savings_potential': f'${random.randint(140000, 630000):,}',
        'maverick_spend': f'{random.randint(5, 15)}%',
        'contract_compliance': f'{random.randint(85, 98)}%',
        'average_po_value': f'${random.randint(5000, 50000):,}',
        'po_count': random.randint(100, 1000),
        'recommendations': [
            'Consolidate suppliers in office supplies category',
            'Negotiate better terms with top 3 suppliers',
            'Implement automated approval workflows',
            'Review and optimize contract terms'
        ]
    }
    return mock_analysis

# Made with Bob
