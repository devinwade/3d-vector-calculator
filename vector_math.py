from math import sqrt

def distance_3d(p1, p2):
    """calculate the 3d distance of 2 objects"""
    x1, y1, z1 = p1
    x2, y2, z2 = p2

    dx = x2 - x1
    dy = y2 - y1
    dz = z2 - z1

    ddx = dx ** 2
    ddy = dy ** 2
    ddz = dz ** 2

    total_sum = ddx + ddy + ddz
    distance = sqrt(total_sum)
    return distance