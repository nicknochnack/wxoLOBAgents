from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission
from datetime import datetime, timedelta
import random

@tool(
    name='get_candidate_info',
    description='Retrieves detailed information about a job candidate including application status, interview history, and assessment scores',
    permission=ToolPermission.ADMIN
)
def get_candidate_info(candidate_id: str):
    """Get comprehensive candidate information"""
    application_statuses = ['Applied', 'Screening', 'Phone Interview', 'Technical Interview', 'Final Interview', 'Offer Extended', 'Hired', 'Rejected']
    job_titles = ['Software Engineer', 'Product Manager', 'Data Analyst', 'Sales Representative', 'Marketing Manager', 'HR Specialist']
    sources = ['LinkedIn', 'Indeed', 'Company Website', 'Referral', 'Recruiter', 'Job Fair']
    
    mock_data = {
        'candidate_id': candidate_id,
        'candidate_name': f'Candidate_{random.randint(1000, 9999)}',
        'email': f'candidate{random.randint(100, 999)}@example.com',
        'phone': f'+1-555-{random.randint(1000, 9999)}',
        'position_applied': random.choice(job_titles),
        'application_date': (datetime.now() - timedelta(days=random.randint(1, 60))).strftime('%Y-%m-%d'),
        'application_status': random.choice(application_statuses),
        'source': random.choice(sources),
        'years_experience': random.randint(1, 15),
        'education': random.choice(['Bachelor\'s', 'Master\'s', 'PhD', 'Associate\'s']),
        'current_company': f'Company_{random.randint(100, 999)}',
        'current_title': random.choice(job_titles),
        'expected_salary': f'${random.randint(60000, 200000):,}',
        'notice_period': f'{random.randint(2, 8)} weeks',
        'skills': random.sample(['Python', 'Java', 'Leadership', 'Communication', 'Project Management', 'Data Analysis', 'Sales', 'Marketing'], random.randint(3, 6)),
        'assessment_scores': {
            'technical': random.randint(60, 100),
            'cultural_fit': random.randint(60, 100),
            'communication': random.randint(60, 100),
            'problem_solving': random.randint(60, 100)
        },
        'interviews_completed': random.randint(0, 4),
        'next_interview_date': (datetime.now() + timedelta(days=random.randint(3, 14))).strftime('%Y-%m-%d') if random.choice([True, False]) else None,
        'recruiter': f'Recruiter_{random.randint(10, 99)}',
        'hiring_manager': f'Manager_{random.randint(100, 999)}',
        'referral_bonus_eligible': random.choice([True, False]),
        'notes': 'Strong candidate with relevant experience'
    }
    return mock_data


@tool(
    name='process_onboarding',
    description='Manages employee onboarding process including documentation, equipment setup, and training schedules',
    permission=ToolPermission.ADMIN
)
def process_onboarding(employee_id: str, start_date: str):
    """Process new employee onboarding"""
    departments = ['Engineering', 'Sales', 'Marketing', 'Finance', 'HR', 'Operations']
    
    onboarding_tasks = [
        {'task': 'Complete I-9 and tax forms', 'status': random.choice(['Pending', 'Completed']), 'due_date': start_date},
        {'task': 'Setup email and system access', 'status': random.choice(['Pending', 'In Progress', 'Completed']), 'due_date': start_date},
        {'task': 'Order laptop and equipment', 'status': random.choice(['Pending', 'Ordered', 'Delivered']), 'due_date': (datetime.strptime(start_date, '%Y-%m-%d') - timedelta(days=3)).strftime('%Y-%m-%d')},
        {'task': 'Schedule orientation session', 'status': random.choice(['Pending', 'Scheduled']), 'due_date': start_date},
        {'task': 'Assign mentor/buddy', 'status': random.choice(['Pending', 'Assigned']), 'due_date': start_date},
        {'task': 'Enroll in benefits', 'status': random.choice(['Pending', 'Completed']), 'due_date': (datetime.strptime(start_date, '%Y-%m-%d') + timedelta(days=30)).strftime('%Y-%m-%d')},
        {'task': 'Complete compliance training', 'status': random.choice(['Pending', 'In Progress']), 'due_date': (datetime.strptime(start_date, '%Y-%m-%d') + timedelta(days=7)).strftime('%Y-%m-%d')}
    ]
    
    mock_response = {
        'employee_id': employee_id,
        'employee_name': f'Employee_{random.randint(1000, 9999)}',
        'start_date': start_date,
        'department': random.choice(departments),
        'position': random.choice(['Software Engineer', 'Product Manager', 'Sales Rep', 'Analyst', 'Manager']),
        'manager': f'Manager_{random.randint(100, 999)}',
        'onboarding_status': random.choice(['Not Started', 'In Progress', 'Completed']),
        'completion_percentage': random.randint(0, 100),
        'onboarding_tasks': onboarding_tasks,
        'tasks_completed': sum(1 for task in onboarding_tasks if task['status'] == 'Completed'),
        'tasks_pending': sum(1 for task in onboarding_tasks if task['status'] == 'Pending'),
        'equipment_assigned': {
            'laptop': random.choice(['MacBook Pro', 'Dell XPS', 'ThinkPad']),
            'monitor': random.choice(['Yes', 'No']),
            'phone': random.choice(['iPhone', 'Android', 'None']),
            'accessories': random.choice(['Keyboard, Mouse, Headset', 'Standard Kit'])
        },
        'training_schedule': [
            {'course': 'Company Orientation', 'date': start_date, 'duration': '4 hours'},
            {'course': 'Compliance Training', 'date': (datetime.strptime(start_date, '%Y-%m-%d') + timedelta(days=2)).strftime('%Y-%m-%d'), 'duration': '2 hours'},
            {'course': 'Department Overview', 'date': (datetime.strptime(start_date, '%Y-%m-%d') + timedelta(days=3)).strftime('%Y-%m-%d'), 'duration': '3 hours'}
        ],
        'buddy_assigned': f'Employee_{random.randint(1000, 9999)}',
        'first_day_checklist_sent': random.choice([True, False]),
        'workspace_prepared': random.choice([True, False])
    }
    return mock_response


@tool(
    name='calculate_payroll',
    description='Calculates employee payroll including salary, deductions, taxes, and benefits',
    permission=ToolPermission.ADMIN
)
def calculate_payroll(employee_id: str, pay_period: str):
    """Calculate payroll for an employee"""
    
    base_salary = random.randint(50000, 200000)
    gross_pay = base_salary / 26  # Bi-weekly
    
    deductions = {
        'federal_tax': gross_pay * random.uniform(0.15, 0.25),
        'state_tax': gross_pay * random.uniform(0.03, 0.08),
        'social_security': gross_pay * 0.062,
        'medicare': gross_pay * 0.0145,
        'health_insurance': random.uniform(100, 300),
        '401k': gross_pay * random.uniform(0.03, 0.06),
        'other': random.uniform(0, 50)
    }
    
    total_deductions = sum(deductions.values())
    net_pay = gross_pay - total_deductions
    
    mock_payroll = {
        'employee_id': employee_id,
        'employee_name': f'Employee_{random.randint(1000, 9999)}',
        'pay_period': pay_period,
        'pay_date': (datetime.now() + timedelta(days=random.randint(1, 7))).strftime('%Y-%m-%d'),
        'annual_salary': f'${base_salary:,}',
        'pay_frequency': 'Bi-weekly',
        'gross_pay': f'${gross_pay:,.2f}',
        'deductions': {k: f'${v:,.2f}' for k, v in deductions.items()},
        'total_deductions': f'${total_deductions:,.2f}',
        'net_pay': f'${net_pay:,.2f}',
        'year_to_date': {
            'gross': f'${gross_pay * random.randint(10, 20):,.2f}',
            'deductions': f'${total_deductions * random.randint(10, 20):,.2f}',
            'net': f'${net_pay * random.randint(10, 20):,.2f}'
        },
        'payment_method': random.choice(['Direct Deposit', 'Check']),
        'bank_account': f'****{random.randint(1000, 9999)}',
        'hours_worked': random.randint(75, 85) if random.choice([True, False]) else 80,
        'overtime_hours': random.randint(0, 10),
        'bonus': f'${random.randint(0, 5000):,}' if random.choice([True, False]) else '$0.00',
        'reimbursements': f'${random.randint(0, 500):,}' if random.choice([True, False]) else '$0.00'
    }
    return mock_payroll


@tool(
    name='get_employee_support_ticket',
    description='Retrieves employee support ticket information for HR inquiries and issues',
    permission=ToolPermission.ADMIN
)
def get_employee_support_ticket(ticket_id: str):
    """Get employee support ticket details"""
    ticket_categories = ['Benefits', 'Payroll', 'Time Off', 'Policy Question', 'IT Access', 'Training', 'Performance Review']
    ticket_statuses = ['Open', 'In Progress', 'Pending Employee', 'Resolved', 'Closed']
    priorities = ['Low', 'Medium', 'High', 'Urgent']
    
    mock_ticket = {
        'ticket_id': ticket_id,
        'employee_id': f'EMP-{random.randint(1000, 9999)}',
        'employee_name': f'Employee_{random.randint(1000, 9999)}',
        'category': random.choice(ticket_categories),
        'subject': f'Question about {random.choice(ticket_categories).lower()}',
        'description': 'Employee inquiry regarding HR policy or service',
        'priority': random.choice(priorities),
        'status': random.choice(ticket_statuses),
        'created_date': (datetime.now() - timedelta(days=random.randint(1, 30))).strftime('%Y-%m-%d %H:%M:%S'),
        'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'assigned_to': f'HR_Rep_{random.randint(10, 99)}',
        'department': random.choice(['HR Operations', 'Benefits', 'Payroll', 'Talent Management']),
        'resolution_time_hours': random.randint(1, 48) if random.choice([True, False]) else None,
        'sla_status': random.choice(['Within SLA', 'At Risk', 'Breached']),
        'employee_satisfaction': random.randint(1, 5) if random.choice([True, False]) else None,
        'related_tickets': random.randint(0, 3),
        'attachments': random.randint(0, 3),
        'notes': 'Ticket being processed by HR team',
        'next_action': random.choice(['Await employee response', 'Research policy', 'Escalate to manager', 'Close ticket'])
    }
    return mock_ticket


@tool(
    name='manage_compensation',
    description='Manages employee compensation including salary reviews, raises, bonuses, and equity',
    permission=ToolPermission.ADMIN
)
def manage_compensation(employee_id: str, action: str):
    """Manage employee compensation and reviews"""
    actions = ['salary_review', 'merit_increase', 'promotion', 'bonus', 'equity_grant']
    
    if action not in actions:
        action = random.choice(actions)
    
    current_salary = random.randint(60000, 200000)
    
    compensation_data = {
        'employee_id': employee_id,
        'employee_name': f'Employee_{random.randint(1000, 9999)}',
        'action': action,
        'current_salary': f'${current_salary:,}',
        'department': random.choice(['Engineering', 'Sales', 'Marketing', 'Finance', 'HR', 'Operations']),
        'position': random.choice(['Individual Contributor', 'Senior IC', 'Manager', 'Senior Manager', 'Director']),
        'tenure_years': random.randint(1, 15),
        'last_review_date': (datetime.now() - timedelta(days=random.randint(180, 365))).strftime('%Y-%m-%d'),
        'performance_rating': random.choice(['Exceeds Expectations', 'Meets Expectations', 'Needs Improvement']),
        'market_position': random.choice(['Below Market', 'At Market', 'Above Market']),
        'compa_ratio': round(random.uniform(0.85, 1.15), 2)
    }
    
    if action == 'salary_review':
        compensation_data['review_type'] = 'Annual Salary Review'
        compensation_data['recommended_increase'] = f'{random.uniform(2, 8):.1f}%'
        compensation_data['new_salary'] = f'${int(current_salary * random.uniform(1.02, 1.08)):,}'
        compensation_data['effective_date'] = (datetime.now() + timedelta(days=random.randint(30, 90))).strftime('%Y-%m-%d')
    elif action == 'merit_increase':
        increase_pct = random.uniform(3, 10)
        compensation_data['increase_percentage'] = f'{increase_pct:.1f}%'
        compensation_data['increase_amount'] = f'${int(current_salary * increase_pct / 100):,}'
        compensation_data['new_salary'] = f'${int(current_salary * (1 + increase_pct / 100)):,}'
        compensation_data['reason'] = 'Merit-based performance increase'
    elif action == 'promotion':
        increase_pct = random.uniform(10, 20)
        compensation_data['new_title'] = random.choice(['Senior Engineer', 'Lead Engineer', 'Manager', 'Senior Manager'])
        compensation_data['salary_increase'] = f'{increase_pct:.1f}%'
        compensation_data['new_salary'] = f'${int(current_salary * (1 + increase_pct / 100)):,}'
        compensation_data['effective_date'] = (datetime.now() + timedelta(days=random.randint(14, 60))).strftime('%Y-%m-%d')
    elif action == 'bonus':
        compensation_data['bonus_type'] = random.choice(['Annual', 'Spot', 'Performance', 'Retention'])
        compensation_data['bonus_amount'] = f'${random.randint(5000, 50000):,}'
        compensation_data['bonus_percentage'] = f'{random.uniform(5, 25):.1f}% of salary'
        compensation_data['payment_date'] = (datetime.now() + timedelta(days=random.randint(30, 90))).strftime('%Y-%m-%d')
    elif action == 'equity_grant':
        compensation_data['grant_type'] = random.choice(['RSU', 'Stock Options', 'Performance Shares'])
        compensation_data['shares_granted'] = random.randint(100, 5000)
        compensation_data['vesting_schedule'] = '4 years with 1 year cliff'
        compensation_data['grant_date'] = datetime.now().strftime('%Y-%m-%d')
        compensation_data['estimated_value'] = f'${random.randint(10000, 200000):,}'
    
    compensation_data['approval_required'] = random.choice([True, False])
    compensation_data['approver'] = f'Director_{random.randint(10, 99)}' if compensation_data['approval_required'] else None
    compensation_data['budget_impact'] = f'${random.randint(5000, 50000):,}'
    
    return compensation_data

# Made with Bob
