# src/model/optimization_model.py
import pandas as pd
import gurobipy as gp
from gurobipy import GRB

def optimize_flight_path(df):
    """Optimize flight route selection using Gurobi"""
    routes = df['route_id'].tolist()
    fuel = dict(zip(df['route_id'], df['fuel_estimate']))

    model = gp.Model("flight_path")
    x = model.addVars(routes, vtype=GRB.BINARY, name="route")
    model.setObjective(gp.quicksum(fuel[r] * x[r] for r in routes), GRB.MINIMIZE)
    model.addConstr(gp.quicksum(x[r] for r in routes) == 1)
    model.optimize()

    best_route = None
    for r in routes:
        if x[r].X > 0.5:
            best_route = df[df['route_id'] == r].to_dict('records')[0]
            break

    return best_route
