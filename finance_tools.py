from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission
from datetime import datetime, timedelta
import random

@tool(
    name='get_expense_report',
    description='Retrieves expense report details including submitted expenses, approval status, and reimbursement information',
    permission=ToolPermission.ADMIN
)
def get_expense_report(report_id: str):
    """Get detailed expense report information"""
    expense_categories = ['Travel', 'Meals', 'Lodging', 'Transportation', 'Office Supplies', 'Client Entertainment']
    approval_statuses = ['Pending', 'Approved', 'Rejected', 'Needs Clarification', 'Paid']
    
    expenses = []
    for _ in range(random.randint(3, 8)):
        expenses.append({
            'date': (datetime.now() - timedelta(days=random.randint(1, 30))).strftime('%Y-%m-%d'),
            'category': random.choice(expense_categories),
            'description': f'Business expense for {random.choice(expense_categories).lower()}',
            'amount': f'${random.uniform(20, 500):.2f}',
            'receipt_attached': random.choice([True, False])
        })
    
    total_amount = sum(float(exp['amount'].replace('$', '')) for exp in expenses)
    
    mock_data = {
        'report_id': report_id,
        'employee_id': f'EMP-{random.randint(1000, 9999)}',
        'employee_name': f'Employee_{random.randint(100, 999)}',
        'submission_date': (datetime.now() - timedelta(days=random.randint(1, 15))).strftime('%Y-%m-%d'),
        'report_period': f'{(datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")} to {datetime.now().strftime("%Y-%m-%d")}',
        'approval_status': random.choice(approval_statuses),
        'approver': f'Manager_{random.randint(100, 999)}',
        'total_amount': f'${total_amount:.2f}',
        'expenses': expenses,
        'policy_violations': random.randint(0, 2),
        'reimbursement_method': random.choice(['Direct Deposit', 'Check', 'Payroll']),
        'expected_payment_date': (datetime.now() + timedelta(days=random.randint(5, 15))).strftime('%Y-%m-%d'),
        'notes': 'All receipts attached and verified' if random.choice([True, False]) else 'Missing receipts for some items'
    }
    return mock_data


@tool(
    name='process_invoice',
    description='Processes vendor invoices including validation, approval routing, and payment scheduling',
    permission=ToolPermission.ADMIN
)
def process_invoice(invoice_number: str, vendor_id: str, amount: float):
    """Process vendor invoice for payment"""
    invoice_statuses = ['Received', 'Under Review', 'Approved', 'Scheduled for Payment', 'Paid', 'Disputed']
    payment_terms = ['Net 30', 'Net 60', 'Net 90', '2/10 Net 30', 'Due on Receipt']
    
    mock_response = {
        'invoice_number': invoice_number,
        'vendor_id': vendor_id,
        'vendor_name': f'Vendor_{random.randint(100, 999)}',
        'invoice_date': (datetime.now() - timedelta(days=random.randint(1, 30))).strftime('%Y-%m-%d'),
        'invoice_amount': f'${amount:,.2f}',
        'currency': 'USD',
        'payment_terms': random.choice(payment_terms),
        'due_date': (datetime.now() + timedelta(days=random.randint(15, 90))).strftime('%Y-%m-%d'),
        'invoice_status': random.choice(invoice_statuses),
        'po_number': f'PO-{random.randint(100000, 999999)}',
        'gl_account': f'{random.randint(1000, 9999)}-{random.randint(100, 999)}',
        'cost_center': f'CC-{random.randint(1000, 9999)}',
        'three_way_match': random.choice(['Passed', 'Failed', 'Pending']),
        'approval_required': random.choice([True, False]),
        'approver': f'Finance_Manager_{random.randint(10, 99)}',
        'payment_method': random.choice(['ACH', 'Wire Transfer', 'Check', 'Credit Card']),
        'scheduled_payment_date': (datetime.now() + timedelta(days=random.randint(10, 60))).strftime('%Y-%m-%d'),
        'early_payment_discount': f'{random.uniform(0, 2):.1f}%' if random.choice([True, False]) else 'N/A',
        'processing_notes': 'Invoice validated and ready for payment'
    }
    return mock_response


@tool(
    name='generate_financial_report',
    description='Generates comprehensive financial reports including P&L, balance sheet, cash flow, and custom analytics',
    permission=ToolPermission.ADMIN
)
def generate_financial_report(report_type: str, time_period: str = 'month'):
    """Generate financial reports and analytics"""
    report_types = ['Profit & Loss', 'Balance Sheet', 'Cash Flow', 'Budget vs Actual', 'Accounts Receivable Aging']
    
    if report_type not in report_types:
        report_type = random.choice(report_types)
    
    mock_report = {
        'report_type': report_type,
        'time_period': time_period,
        'report_date': datetime.now().strftime('%Y-%m-%d'),
        'fiscal_year': datetime.now().year,
        'fiscal_quarter': f'Q{(datetime.now().month - 1) // 3 + 1}',
        'currency': 'USD',
        'summary_metrics': {
            'total_revenue': f'${random.randint(1000000, 10000000):,}',
            'total_expenses': f'${random.randint(800000, 8000000):,}',
            'net_income': f'${random.randint(100000, 2000000):,}',
            'gross_margin': f'{random.randint(30, 60)}%',
            'operating_margin': f'{random.randint(10, 30)}%',
            'net_margin': f'{random.randint(5, 20)}%'
        },
        'revenue_breakdown': {
            'Product Sales': f'${random.randint(500000, 5000000):,}',
            'Services': f'${random.randint(300000, 3000000):,}',
            'Subscriptions': f'${random.randint(200000, 2000000):,}'
        },
        'expense_breakdown': {
            'Cost of Goods Sold': f'${random.randint(400000, 4000000):,}',
            'Operating Expenses': f'${random.randint(200000, 2000000):,}',
            'Sales & Marketing': f'${random.randint(100000, 1000000):,}',
            'R&D': f'${random.randint(100000, 1000000):,}',
            'G&A': f'${random.randint(100000, 1000000):,}'
        },
        'cash_position': f'${random.randint(500000, 5000000):,}',
        'accounts_receivable': f'${random.randint(200000, 2000000):,}',
        'accounts_payable': f'${random.randint(150000, 1500000):,}',
        'year_over_year_growth': f'{random.randint(-10, 50)}%',
        'quarter_over_quarter_growth': f'{random.randint(-5, 25)}%',
        'key_insights': [
            'Revenue growth exceeding industry average',
            'Operating expenses well controlled',
            'Strong cash position maintained',
            'Accounts receivable aging within acceptable range'
        ]
    }
    return mock_report


@tool(
    name='conduct_audit',
    description='Conducts financial audits including compliance checks, transaction reviews, and control assessments',
    permission=ToolPermission.ADMIN
)
def conduct_audit(audit_type: str, department: str = 'all'):
    """Conduct financial audit and compliance review"""
    audit_types = ['Internal Control', 'Expense Compliance', 'Revenue Recognition', 'Inventory', 'Payroll']
    findings_severity = ['Critical', 'High', 'Medium', 'Low', 'Informational']
    
    if audit_type not in audit_types:
        audit_type = random.choice(audit_types)
    
    findings = []
    for _ in range(random.randint(2, 6)):
        findings.append({
            'finding_id': f'AUD-{random.randint(1000, 9999)}',
            'severity': random.choice(findings_severity),
            'category': random.choice(['Process Gap', 'Policy Violation', 'Documentation Issue', 'Control Weakness']),
            'description': f'Audit finding related to {audit_type.lower()}',
            'recommendation': 'Implement corrective action and update procedures',
            'responsible_party': random.choice(['Finance Manager', 'Department Head', 'Controller', 'CFO']),
            'due_date': (datetime.now() + timedelta(days=random.randint(30, 90))).strftime('%Y-%m-%d')
        })
    
    mock_audit = {
        'audit_id': f'AUDIT-{random.randint(10000, 99999)}',
        'audit_type': audit_type,
        'department': department,
        'audit_date': datetime.now().strftime('%Y-%m-%d'),
        'auditor': f'Auditor_{random.randint(10, 99)}',
        'audit_period': f'{(datetime.now() - timedelta(days=90)).strftime("%Y-%m-%d")} to {datetime.now().strftime("%Y-%m-%d")}',
        'scope': f'Review of {audit_type.lower()} processes and controls',
        'overall_rating': random.choice(['Satisfactory', 'Needs Improvement', 'Unsatisfactory']),
        'compliance_score': random.randint(70, 100),
        'transactions_reviewed': random.randint(100, 1000),
        'exceptions_found': random.randint(0, 20),
        'findings': findings,
        'total_findings': len(findings),
        'critical_findings': sum(1 for f in findings if f['severity'] == 'Critical'),
        'recommendations_count': len(findings),
        'follow_up_required': random.choice([True, False]),
        'next_audit_date': (datetime.now() + timedelta(days=random.randint(180, 365))).strftime('%Y-%m-%d'),
        'executive_summary': f'Audit of {audit_type} completed with {len(findings)} findings identified. Overall controls are {"adequate" if random.choice([True, False]) else "need strengthening"}.'
    }
    return mock_audit


@tool(
    name='track_accounts_receivable',
    description='Tracks accounts receivable aging, outstanding invoices, and collection activities',
    permission=ToolPermission.ADMIN
)
def track_accounts_receivable(customer_id: str | None = None):
    """Track accounts receivable and aging analysis"""
    
    if customer_id:
        # Single customer AR details
        mock_data = {
            'customer_id': customer_id,
            'customer_name': f'Customer_{random.randint(1000, 9999)}',
            'total_outstanding': f'${random.randint(10000, 500000):,}',
            'current': f'${random.randint(5000, 200000):,}',
            '1_30_days': f'${random.randint(2000, 100000):,}',
            '31_60_days': f'${random.randint(1000, 80000):,}',
            '61_90_days': f'${random.randint(500, 50000):,}',
            'over_90_days': f'${random.randint(0, 70000):,}',
            'credit_limit': f'${random.randint(100000, 1000000):,}',
            'credit_available': f'${random.randint(50000, 500000):,}',
            'payment_terms': random.choice(['Net 30', 'Net 60', 'Net 90']),
            'average_days_to_pay': random.randint(25, 75),
            'last_payment_date': (datetime.now() - timedelta(days=random.randint(1, 60))).strftime('%Y-%m-%d'),
            'last_payment_amount': f'${random.randint(5000, 100000):,}',
            'collection_status': random.choice(['Current', 'Follow-up Required', 'In Collections', 'Legal Action']),
            'risk_rating': random.choice(['Low', 'Medium', 'High']),
            'open_invoices': random.randint(1, 15)
        }
    else:
        # Overall AR summary
        mock_data = {
            'report_date': datetime.now().strftime('%Y-%m-%d'),
            'total_ar': f'${random.randint(1000000, 10000000):,}',
            'current': f'${random.randint(500000, 5000000):,}',
            '1_30_days': f'${random.randint(200000, 2000000):,}',
            '31_60_days': f'${random.randint(150000, 1500000):,}',
            '61_90_days': f'${random.randint(100000, 1000000):,}',
            'over_90_days': f'${random.randint(50000, 500000):,}',
            'days_sales_outstanding': random.randint(35, 65),
            'collection_effectiveness': f'{random.randint(85, 98)}%',
            'bad_debt_reserve': f'${random.randint(50000, 500000):,}',
            'customers_over_limit': random.randint(0, 10),
            'customers_past_due': random.randint(5, 50),
            'total_customers': random.randint(100, 1000),
            'average_invoice_age': random.randint(30, 60),
            'collection_activities_pending': random.randint(10, 100),
            'projected_collections_30_days': f'${random.randint(500000, 3000000):,}',
            'at_risk_amount': f'${random.randint(100000, 1000000):,}'
        }
    
    return mock_data

# Made with Bob
