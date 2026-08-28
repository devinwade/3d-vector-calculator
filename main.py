
from vector_math import distance_3d
def get_float_input(prompt: str) -> float:
    """prompt user for numeric input, retrying on invalid entry"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_point(point_name):
    """collect X, Y, Z inputs from the user."""
    print(f"\nEnter coordinates for {point_name}:")
    x = get_float_input("  X: ")
    y = get_float_input("  Y: ")
    z = get_float_input("  Z: ")
    return (x, y, z)

if __name__ == "__main__":
    print("--- 3D Distance Calculator ---")
    
    point_a = get_point("Object A")
    point_b = get_point("Object B")
    
    result = distance_3d(point_a, point_b)
    
    print(f"\nDistance between objects: {result:.2f} units")