import numpy as np
import matplotlib.pyplot as plt

R = 3
d = 1.5
r = 1
theta = np.arange(0.001, 2*np.pi, 0.001)
theta1 = np.arange(0.001, 2.034, 0.001)
theta2 = np.arange(2.034, 2*np.pi-2.034, 0.001)
theta3 = np.arange(2*np.pi-2.034, 2*np.pi, 0.001)

t = ((R * np.sin(- 2*np.arctan2((np.sqrt(R**2/np.tan(theta)**2 - d**2 + R**2) + R/np.tan(theta)*(theta-np.pi)/abs(theta-np.pi)), (d+R)))
          * 1/np.sin(theta)*(theta-np.pi)/abs(theta-np.pi)) - r)

plt.plot(theta, t)
#plt.plot(theta, 1/np.tan(theta) * (theta-np.pi)/abs(theta-np.pi))
plt.xlabel('Theta')
plt.ylabel('t [mm]')
plt.show()

phi = np.arcsin(1/R * (r+t)*np.sin(theta))
plt.plot(theta1, phi[0:len(theta1)])
plt.plot(theta2, np.pi - phi[len(theta1):len(theta1)+len(theta2)])
plt.plot(theta3, 2*np.pi + phi[len(theta1)+len(theta2):])
plt.plot([0, 2.034], [np.pi/2, np.pi/2], 'k')
plt.plot([2.034, 2.034], [0, np.pi/2], 'k')
plt.plot([0, 2*np.pi-2.034], [np.pi*3/2, np.pi*3/2], 'k')
plt.plot([2*np.pi-2.034, 2*np.pi-2.034], [0, np.pi*3/2], 'k')
plt.plot([0, 2*np.pi], [2*np.pi, 2*np.pi], 'k')
plt.plot([2*np.pi, 2*np.pi], [0, 2*np.pi], 'k')

plt.xlabel('Theta')
plt.ylabel('Phi')
plt.show()

X = np.cos(theta) * R - d
Y = np.sin(theta) * R

x = np.cos(theta) * r
y = np.sin(theta) * r

plt.plot(X, Y)
plt.plot(x, y)
plt.axis("equal")

def circle_line_segment_intersection(circle_center, circle_radius, pt1, pt2, full_line=True, tangent_tol=1e-9):
    """ Find the points at which a circle intersects a line-segment.  This can happen at 0, 1, or 2 points.

    :param circle_center: The (x, y) location of the circle center
    :param circle_radius: The radius of the circle
    :param pt1: The (x, y) location of the first point of the segment
    :param pt2: The (x, y) location of the second point of the segment
    :param full_line: True to find intersections along full line - not just in the segment.  False will just return intersections within the segment.
    :param tangent_tol: Numerical tolerance at which we decide the intersections are close enough to consider it a tangent
    :return Sequence[Tuple[float, float]]: A list of length 0, 1, or 2, where each element is a point at which the circle intercepts a line segment.

    Note: We follow: http://mathworld.wolfram.com/Circle-LineIntersection.html
    """

    (p1x, p1y), (p2x, p2y), (cx, cy) = pt1, pt2, circle_center
    (x1, y1), (x2, y2) = (p1x - cx, p1y - cy), (p2x - cx, p2y - cy)
    dx, dy = (x2 - x1), (y2 - y1)
    dr = (dx ** 2 + dy ** 2)**.5
    big_d = x1 * y2 - x2 * y1
    discriminant = circle_radius ** 2 * dr ** 2 - big_d ** 2

    if discriminant < 0:  # No intersection between circle and line
        return []
    else:  # There may be 0, 1, or 2 intersections with the segment
        intersections = [
            (cx + (big_d * dy + sign * (-1 if dy < 0 else 1) * dx * discriminant**.5) / dr ** 2,
             cy + (-big_d * dx + sign * abs(dy) * discriminant**.5) / dr ** 2)
            for sign in ((1, -1) if dy < 0 else (-1, 1))]  # This makes sure the order along the segment is correct
        if not full_line:  # If only considering the segment, filter out intersections that do not fall within the segment
            fraction_along_segment = [(xi - p1x) / dx if abs(dx) > abs(dy) else (yi - p1y) / dy for xi, yi in intersections]
            intersections = [pt for pt, frac in zip(intersections, fraction_along_segment) if 0 <= frac <= 1]
        if len(intersections) == 2 and abs(discriminant) <= tangent_tol:  # If line is tangent to circle, return just one point (as both intersections have same location)
            return [intersections[0]]
        else:
            return intersections

contacts = []
for i in theta:
    intersections = circle_line_segment_intersection((-d, 0), R, (0, 0), (10*np.cos(i), 10*np.sin(i)), False)

    for intersection in intersections:
        contacts.append(intersection)

for intersection in contacts:
    plt.plot(intersection[0], intersection[1], '*')

plt.show()

dist = []
for intersection in contacts:
    dist.append(np.sqrt(intersection[0] ** 2 + intersection[1] ** 2) - r)

plt.plot(theta, t)
plt.plot(theta, dist)
plt.xlabel('Theta')
plt.ylabel('t [mm]')
plt.show()
