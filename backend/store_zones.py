"""
Store Zone Definitions for Sales Simulation
Maps physical store areas to traffic patterns and sales performance
"""

STORE_ZONES = {
    'entrance_zone': {
        'name': 'Entrance Zone',
        'zone_id': 'entrance_zone',
        'type': 'high_traffic',
        'location': 'Bottom center, near entrance doors',
        'avg_daily_footfall': 2500,
        'square_footage': 150,
        'traffic_pattern': 'All customers enter here, natural starting point',
        'best_for': ['New arrivals', 'Promotional items', 'Seasonal highlights', 'Hero products'],
        'multiplier': 1.5,  # 50% boost vs baseline
        'coordinates': {
            'canvas': {'x': 500, 'y': 600},  # Center-bottom on canvas
            'polygon': [  # Define zone boundaries
                {'x': 200, 'y': 550},
                {'x': 800, 'y': 550},
                {'x': 800, 'y': 700},
                {'x': 200, 'y': 700}
            ]
        },
        'color': '#10b981',  # Green
        'dwell_time_seconds': 45,
        'conversion_rate': 0.18,
        'revenue_per_sqft_daily': 125
    },
    
    'checkout_zone': {
        'name': 'Checkout/Tills',
        'zone_id': 'checkout_zone',
        'type': 'high_traffic',
        'location': 'Bottom right corner with tills',
        'avg_daily_footfall': 2000,
        'square_footage': 80,
        'traffic_pattern': 'Every purchasing customer passes through',
        'best_for': ['Impulse items', 'Small accessories', 'Clearance', 'Add-on items'],
        'multiplier': 1.4,  # 40% boost (impulse purchases)
        'coordinates': {
            'canvas': {'x': 850, 'y': 600},
            'polygon': [
                {'x': 750, 'y': 550},
                {'x': 1000, 'y': 550},
                {'x': 1000, 'y': 700},
                {'x': 750, 'y': 700}
            ]
        },
        'color': '#10b981',  # Green
        'dwell_time_seconds': 120,  # Queue time
        'conversion_rate': 0.25,  # High impulse conversion
        'revenue_per_sqft_daily': 180
    },
    
    'center_displays': {
        'name': 'Center Floor Displays',
        'zone_id': 'center_displays',
        'type': 'medium_traffic',
        'location': 'Center of store (main fixtures area)',
        'avg_daily_footfall': 1500,
        'square_footage': 200,
        'traffic_pattern': 'Customers exploring main floor',
        'best_for': ['Featured collections', 'Mid-price items', 'Crossover categories', 'Coordinated sets'],
        'multiplier': 1.2,  # 20% boost
        'coordinates': {
            'canvas': {'x': 500, 'y': 350},
            'polygon': [
                {'x': 250, 'y': 250},
                {'x': 750, 'y': 250},
                {'x': 750, 'y': 450},
                {'x': 250, 'y': 450}
            ]
        },
        'color': '#f59e0b',  # Yellow
        'dwell_time_seconds': 90,
        'conversion_rate': 0.15,
        'revenue_per_sqft_daily': 95
    },
    
    'right_wall': {
        'name': 'Right Wall',
        'zone_id': 'right_wall',
        'type': 'medium_traffic',
        'location': 'Right perimeter wall',
        'avg_daily_footfall': 1200,
        'square_footage': 180,
        'traffic_pattern': 'Natural flow from entrance to checkout',
        'best_for': ['Premium items', 'Organized categories', 'Shoes', 'Bags', 'Destination products'],
        'multiplier': 1.1,  # 10% boost
        'coordinates': {
            'canvas': {'x': 900, 'y': 350},
            'polygon': [
                {'x': 800, 'y': 100},
                {'x': 1000, 'y': 100},
                {'x': 1000, 'y': 530},
                {'x': 800, 'y': 530}
            ]
        },
        'color': '#f59e0b',  # Yellow
        'dwell_time_seconds': 60,
        'conversion_rate': 0.14,
        'revenue_per_sqft_daily': 85
    },
    
    'left_wall': {
        'name': 'Left Wall',
        'zone_id': 'left_wall',
        'type': 'low_traffic',
        'location': 'Left perimeter wall',
        'avg_daily_footfall': 800,
        'square_footage': 180,
        'traffic_pattern': 'Customers naturally veer right, left less visited',
        'best_for': ['Basics', 'Stock depth', 'Destination categories', 'Fitting rooms adjacency'],
        'multiplier': 0.9,  # 10% penalty
        'coordinates': {
            'canvas': {'x': 100, 'y': 350},
            'polygon': [
                {'x': 0, 'y': 100},
                {'x': 200, 'y': 100},
                {'x': 200, 'y': 530},
                {'x': 0, 'y': 530}
            ]
        },
        'color': '#ef4444',  # Red
        'dwell_time_seconds': 50,
        'conversion_rate': 0.11,
        'revenue_per_sqft_daily': 65
    },
    
    'back_wall': {
        'name': 'Back Wall',
        'zone_id': 'back_wall',
        'type': 'low_traffic',
        'location': 'Top perimeter (far from entrance)',
        'avg_daily_footfall': 600,
        'square_footage': 200,
        'traffic_pattern': 'Only deliberate shoppers reach here',
        'best_for': ['Clearance', 'Basics with high stock', 'Destination items', 'Large inventory items'],
        'multiplier': 0.7,  # 30% penalty
        'coordinates': {
            'canvas': {'x': 500, 'y': 100},
            'polygon': [
                {'x': 220, 'y': 0},
                {'x': 780, 'y': 0},
                {'x': 780, 'y': 200},
                {'x': 220, 'y': 200}
            ]
        },
        'color': '#ef4444',  # Red
        'dwell_time_seconds': 40,
        'conversion_rate': 0.09,
        'revenue_per_sqft_daily': 50
    },
    
    'fitting_rooms': {
        'name': 'Near Fitting Rooms',
        'zone_id': 'fitting_rooms',
        'type': 'medium_traffic',
        'location': 'Adjacent to fitting areas (left side)',
        'avg_daily_footfall': 1000,
        'square_footage': 100,
        'traffic_pattern': 'Customers waiting or browsing while others try on',
        'best_for': ['Accessories', 'Add-on items', 'Size-flexible products', 'Complementary pieces'],
        'multiplier': 1.15,  # 15% boost
        'coordinates': {
            'canvas': {'x': 100, 'y': 550},
            'polygon': [
                {'x': 0, 'y': 480},
                {'x': 200, 'y': 480},
                {'x': 200, 'y': 620},
                {'x': 0, 'y': 620}
            ]
        },
        'color': '#f59e0b',  # Yellow
        'dwell_time_seconds': 180,  # Long dwell time
        'conversion_rate': 0.16,
        'revenue_per_sqft_daily': 90
    }
}

def get_zone_for_position(x: float, y: float) -> dict:
    """
    Given a canvas position, return which zone it belongs to
    Uses point-in-polygon algorithm
    """
    for zone_id, zone in STORE_ZONES.items():
        polygon = zone['coordinates']['polygon']
        if point_in_polygon(x, y, polygon):
            return zone
    return None

def point_in_polygon(x: float, y: float, polygon: list) -> bool:
    """Check if point (x,y) is inside polygon"""
    n = len(polygon)
    inside = False
    
    p1x, p1y = polygon[0]['x'], polygon[0]['y']
    for i in range(1, n + 1):
        p2x, p2y = polygon[i % n]['x'], polygon[i % n]['y']
        if y > min(p1y, p2y):
            if y <= max(p1y, p2y):
                if x <= max(p1x, p2x):
                    if p1y != p2y:
                        xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                    if p1x == p2x or x <= xinters:
                        inside = not inside
        p1x, p1y = p2x, p2y
    
    return inside

def get_traffic_flow_arrows():
    """Return arrow coordinates for visualizing customer traffic flow"""
    return [
        {
            'from': {'x': 500, 'y': 650},  # Entrance
            'to': {'x': 500, 'y': 400},    # Center
            'label': 'Main flow'
        },
        {
            'from': {'x': 500, 'y': 650},  # Entrance
            'to': {'x': 850, 'y': 600},    # Checkout
            'label': 'To checkout'
        },
        {
            'from': {'x': 500, 'y': 350},  # Center
            'to': {'x': 900, 'y': 350},    # Right wall
            'label': 'Browse right'
        }
    ]
