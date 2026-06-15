from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission
from datetime import datetime, timedelta
import random

@tool(
    name='check_inventory',
    description='Checks current inventory levels, stock status, and reorder recommendations for products',
    permission=ToolPermission.ADMIN
)
def check_inventory(product_id: str):
    """Get current inventory status and stock levels"""
    stock_statuses = ['In Stock', 'Low Stock', 'Out of Stock', 'Backordered', 'Discontinued']
    warehouses = ['Warehouse_A', 'Warehouse_B', 'Warehouse_C', 'Distribution_Center_1']
    
    mock_data = {
        'product_id': product_id,
        'product_name': f'Product_{random.randint(1000, 9999)}',
        'sku': f'SKU-{random.randint(10000, 99999)}',
        'current_stock': random.randint(0, 1000),
        'stock_status': random.choice(stock_statuses),
        'reorder_point': random.randint(50, 200),
        'reorder_quantity': random.randint(200, 500),
        'warehouse_location': random.choice(warehouses),
        'unit_cost': f'${random.uniform(10, 500):.2f}',
        'total_value': f'${random.uniform(1000, 50000):.2f}',
        'last_restock_date': (datetime.now() - timedelta(days=random.randint(1, 60))).strftime('%Y-%m-%d'),
        'next_delivery_date': (datetime.now() + timedelta(days=random.randint(5, 30))).strftime('%Y-%m-%d'),
        'average_daily_usage': random.randint(5, 50),
        'days_of_supply': random.randint(0, 90),
        'reorder_recommended': random.choice([True, False])
    }
    return mock_data


@tool(
    name='get_supplier_info',
    description='Retrieves supplier information including performance metrics, reliability scores, and contact details',
    permission=ToolPermission.ADMIN
)
def get_supplier_info(supplier_id: str):
    """Get comprehensive supplier information and performance metrics"""
    supplier_tiers = ['Tier 1 - Strategic', 'Tier 2 - Preferred', 'Tier 3 - Approved', 'Tier 4 - Conditional']
    regions = ['North America', 'Europe', 'Asia Pacific', 'Latin America', 'Middle East']
    
    mock_data = {
        'supplier_id': supplier_id,
        'supplier_name': f'Supplier_{random.randint(100, 999)}',
        'supplier_tier': random.choice(supplier_tiers),
        'region': random.choice(regions),
        'contact_email': f'supplier{random.randint(100, 999)}@example.com',
        'contact_phone': f'+1-555-{random.randint(1000, 9999)}',
        'performance_score': random.randint(60, 100),
        'on_time_delivery_rate': f'{random.randint(85, 99)}%',
        'quality_rating': f'{random.uniform(4.0, 5.0):.1f}/5.0',
        'lead_time_days': random.randint(7, 45),
        'payment_terms': random.choice(['Net 30', 'Net 60', 'Net 90', '2/10 Net 30']),
        'total_spend_ytd': f'${random.randint(100000, 5000000):,}',
        'active_contracts': random.randint(1, 10),
        'sustainability_certified': random.choice([True, False]),
        'risk_level': random.choice(['Low', 'Medium', 'High']),
        'last_audit_date': (datetime.now() - timedelta(days=random.randint(30, 365))).strftime('%Y-%m-%d')
    }
    return mock_data


@tool(
    name='track_shipment',
    description='Tracks the status and location of shipments in transit',
    permission=ToolPermission.ADMIN
)
def track_shipment(tracking_number: str):
    """Track shipment status and estimated delivery"""
    shipment_statuses = ['In Transit', 'Out for Delivery', 'Delivered', 'Delayed', 'At Customs', 'At Warehouse']
    carriers = ['FedEx', 'UPS', 'DHL', 'USPS', 'Freight Carrier']
    
    mock_tracking = {
        'tracking_number': tracking_number,
        'carrier': random.choice(carriers),
        'current_status': random.choice(shipment_statuses),
        'origin': f'City_{random.randint(1, 50)}',
        'destination': f'City_{random.randint(51, 100)}',
        'ship_date': (datetime.now() - timedelta(days=random.randint(1, 10))).strftime('%Y-%m-%d'),
        'estimated_delivery': (datetime.now() + timedelta(days=random.randint(1, 7))).strftime('%Y-%m-%d'),
        'current_location': f'Hub_{random.randint(1, 20)}',
        'last_update': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'package_count': random.randint(1, 50),
        'total_weight': f'{random.randint(10, 1000)} lbs',
        'delivery_attempts': random.randint(0, 2),
        'signature_required': random.choice([True, False]),
        'tracking_events': [
            {'date': (datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d'), 
             'event': random.choice(['Picked up', 'In transit', 'Arrived at hub', 'Departed hub'])}
            for i in range(3)
        ]
    }
    return mock_tracking


@tool(
    name='get_sustainability_metrics',
    description='Retrieves sustainability and environmental impact metrics for supply chain operations',
    permission=ToolPermission.ADMIN
)
def get_sustainability_metrics(time_period: str = 'month'):
    """Get sustainability metrics and environmental impact data"""
    mock_metrics = {
        'time_period': time_period,
        'carbon_footprint_tons': round(random.uniform(100, 1000), 2),
        'carbon_reduction_target': f'{random.randint(10, 30)}%',
        'renewable_energy_usage': f'{random.randint(20, 80)}%',
        'waste_recycled': f'{random.randint(50, 95)}%',
        'water_usage_gallons': random.randint(10000, 100000),
        'sustainable_suppliers': f'{random.randint(40, 90)}%',
        'eco_friendly_packaging': f'{random.randint(60, 95)}%',
        'transportation_emissions': f'{random.randint(500, 5000)} tons CO2',
        'green_certifications': random.randint(3, 15),
        'sustainability_score': random.randint(65, 95),
        'circular_economy_initiatives': random.randint(5, 20),
        'compliance_status': random.choice(['Compliant', 'Needs Improvement', 'Excellent']),
        'esg_rating': random.choice(['A', 'A-', 'B+', 'B']),
        'improvement_recommendations': [
            'Increase renewable energy usage',
            'Optimize transportation routes',
            'Partner with more sustainable suppliers'
        ]
    }
    return mock_metrics


@tool(
    name='analyze_supply_risk',
    description='Analyzes potential supply chain risks and disruptions with mitigation recommendations',
    permission=ToolPermission.ADMIN
)
def analyze_supply_risk(region: str = 'global'):
    """Analyze supply chain risks and provide mitigation strategies"""
    risk_types = ['Geopolitical', 'Natural Disaster', 'Supplier Financial', 'Transportation', 'Demand Volatility', 'Cyber Security']
    risk_levels = ['Critical', 'High', 'Medium', 'Low']
    
    identified_risks = []
    for _ in range(random.randint(3, 6)):
        identified_risks.append({
            'risk_type': random.choice(risk_types),
            'risk_level': random.choice(risk_levels),
            'probability': f'{random.randint(10, 80)}%',
            'potential_impact': f'${random.randint(50000, 5000000):,}',
            'affected_suppliers': random.randint(1, 10),
            'mitigation_strategy': random.choice([
                'Diversify supplier base',
                'Increase safety stock',
                'Implement backup logistics',
                'Negotiate alternative contracts',
                'Monitor closely'
            ])
        })
    
    mock_analysis = {
        'region': region,
        'analysis_date': datetime.now().strftime('%Y-%m-%d'),
        'overall_risk_score': random.randint(30, 80),
        'identified_risks': identified_risks,
        'high_risk_suppliers': random.randint(2, 15),
        'supply_chain_resilience_score': random.randint(60, 95),
        'recommended_actions': [
            'Review and update contingency plans',
            'Conduct supplier audits',
            'Increase inventory buffers for critical items',
            'Establish alternative sourcing options'
        ],
        'estimated_recovery_time': f'{random.randint(5, 30)} days',
        'business_continuity_status': random.choice(['Strong', 'Adequate', 'Needs Improvement'])
    }
    return mock_analysis

# Made with Bob
