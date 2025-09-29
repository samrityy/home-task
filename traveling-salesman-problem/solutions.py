#Traveling Salesman problem with brute-force with backtracking

import math

def tsp_recursive(dist_matrix, start_city=0, city_names=None):
    n = len(dist_matrix)
    inf = math.inf
    visited = [False] * n
    visited[start_city] = True

    def helper(current, visited):
        if all(visited):
            return dist_matrix[current][start_city], [start_city]
        
        min_cost = inf
        min_path = []
        for city in range(n):
            if not visited[city]:
                visited[city] = True
                cost, path = helper(city, visited)
                total_cost = dist_matrix[current][city] + cost
                if total_cost < min_cost:
                    min_cost = total_cost
                    min_path = [city] + path
                # backtrack
                visited[city] = False  
        return min_cost, min_path

    min_cost, path = helper(start_city, visited)

    if city_names:
        route = [city_names[start_city]] + [city_names[i] for i in path]
    else:
        route = [start_city] + path

    return min_cost, route


# Example usage
dist = [
    [0, 10, 15, 20, 25, 30],
    [10, 0, 35, 25, 17, 28],
    [15, 35, 0, 30, 28, 40],
    [20, 25, 30, 0, 22, 16],
    [25, 17, 28, 22, 0, 35],
    [30, 28, 40, 16, 35, 0]
]

cities = ["A", "B", "C", "D", "E", "F"]

cost, route = tsp_recursive(dist, start_city=0, city_names=cities)
print("Shortest route:", " -> ".join(route))
print("Total distance:", cost)
