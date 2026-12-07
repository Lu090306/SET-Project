def generate_points(dimension):
    """Return all points in F_3^dimension as a list of tuples.

    Start with the empty tuple. At each step, extend every tuple
    with one of the three possible coordinates: 0, 1, or 2.
    """
    points = [()]

    for _ in range(dimension):
        longer_points = []

        for point in points:
            for coordinate in range(3):
                longer_points.append(point + (coordinate,))

        points = longer_points

    return points


def third_aligned_point(a, b):
    """Return the third point on the line through distinct points a and b.

    The inputs have the same dimension. The third point c satisfies
    a + b + c = 0, so we calculate -a - b modulo 3 in each coordinate.
    """
    coordinates = []

    for index in range(len(a)):
        coordinate = (-a[index] - b[index]) % 3
        coordinates.append(coordinate)

    return tuple(coordinates)


# First algorithm
def find_maximal_cap_set(points):
    """Return a maximal cap set from the given list of distinct points.

    Visit the points in the given order. Accept a point whenever
    it can be added without completing a line. Every skipped point
    completes a line with two points that stay in the final set.
    """
    cap_set = []

    # Several pairs can forbid the same point. A set stores it once
    # and lets us quickly check whether it is already forbidden.
    forbidden = set()

    for point in points:
        if point in forbidden:
            continue

        # Record the third point on each line through the new point
        # and a point we accepted earlier.
        for old_point in cap_set:
            forbidden.add(third_aligned_point(old_point, point))

        cap_set.append(point)

    return cap_set


# Backtracking
def find_maximum_cap_set(current, points_left, best):
    """Explore extensions of current and return the best cap set found.

    current is the cap set being built in this branch.
    points_left lists the points that can individually extend current.
    best is a cap set already found, which this branch tries to beat.
    """
    if len(current) > len(best):
        best = current

    # Even adding every remaining point would fail to beat best.
    if len(current) + len(points_left) <= len(best):
        return best

    for index, point in enumerate(points_left):
        # This set belongs to the current choice. Duplicate third
        # points are stored once, and membership checks are quick.
        forbidden = set()

        for old_point in current:
            forbidden.add(third_aligned_point(old_point, point))

        # Look only at later candidates so each combination is
        # explored in one order. Remove any newly forbidden points.
        next_points = []
        for candidate in points_left[index + 1:]:
            if candidate not in forbidden:
                next_points.append(candidate)

        # Make a new list so the loop can return to current
        # and try a different point after this call finishes.
        best = find_maximum_cap_set(current + [point], next_points, best)

    return best


dimension = 3
points = generate_points(dimension)

first_cap_set = find_maximal_cap_set(points)
print("First algorithm cap set:", first_cap_set, flush=True)
print("First algorithm size:", len(first_cap_set), flush=True)

maximum_cap_set = find_maximum_cap_set([], points, first_cap_set)
print("Maximum cap set:", maximum_cap_set)
print("Maximum size:", len(maximum_cap_set))