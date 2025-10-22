import pandas as pd
import random

# Sample airports
airports = ['JFK', 'LAX', 'ORD', 'DFW', 'ATL', 'SFO', 'SEA', 'MIA', 'BOS', 'DEN']

# Generate routes
routes = []
for i in range(50):
    origin = random.choice(airports)
    dest = random.choice([a for a in airports if a != origin])
    
    routes.append({
        'route_id': f'R{i+1:03d}',
        'origin': origin,
        'destination': dest,
        'distance_nm': random.randint(500, 3000),
        'legs': random.randint(1, 4),
        'eta_hours': round(random.uniform(1.5, 8.0), 1),
        'fuel_estimate': random.randint(400, 2000),
        'weather_risk': random.choice(['low', 'medium', 'high']),
        'notes': f'Route via {random.randint(1,3)} waypoints'
    })

df = pd.DataFrame(routes)
df.to_csv('data/flight_routes.csv', index=False)
print(f"Generated {len(df)} sample routes")