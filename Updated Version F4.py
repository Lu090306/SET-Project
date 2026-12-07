def generate_points(dimension):
    """Generate all points in F_3^dimension."""
    points = [()]

    for _ in range(dimension):
        longer_points = []

        for point in points:
            for coordinate in range(3):
                longer_points.append(point + (coordinate,))

        points = longer_points

    return points


def third_aligned_point(a, b):
    """Find the third point on the line through a and b."""
    coordinates = []

    # We use c = -a - b modulo 3.
    for index in range(len(a)):
        coordinate = (-a[index] - b[index]) % 3
        coordinates.append(coordinate)

    return tuple(coordinates)


# First algorithm
def find_maximal_cap_set(points):
    """Find a maximal cap set from the given points."""
    cap_set = []
    forbidden = set()

    for point in points:
        if point in forbidden:
            continue

        for old_point in cap_set:
            forbidden.add(third_aligned_point(old_point, point))

        cap_set.append(point)

    return cap_set


# Backtracking
def find_maximum_cap_set(current, points_left, best, target_size=None):
    """Find a maximum cap set using backtracking."""
    if len(current) > len(best):
        best = current
        print("New best size:", len(best), flush=True)

    # Stop when the known maximum is reached.
    if target_size is not None and len(best) >= target_size:
        return best

    for index, point in enumerate(points_left):

        # Stop if we cannot find a larger cap set.
        if len(current) + len(points_left) - index <= len(best):
            break

        forbidden = set()

        for old_point in current:
            forbidden.add(third_aligned_point(old_point, point))

        next_points = []

        for candidate in points_left[index + 1:]:
            if candidate not in forbidden:
                next_points.append(candidate)

        if len(current) + 1 + len(next_points) <= len(best):
            continue

        best = find_maximum_cap_set(
            current + [point], next_points, best, target_size
        )

        # Stop the previous recursive calls too.
        if target_size is not None and len(best) >= target_size:
            return best

    return best


if __name__ == "__main__":
    dimension = 4
    points = generate_points(dimension)
    first_cap_set = find_maximal_cap_set(points)

    print("Dimension:", dimension)
    print("First algorithm cap set:", first_cap_set)
    print("First algorithm size:", len(first_cap_set), flush=True)

    target_size = None
    if dimension == 4:
        target_size = 20

    maximum_cap_set = find_maximum_cap_set(
        [], points, first_cap_set, target_size
    )

    print("Maximum cap set:", maximum_cap_set)
    print("Maximum size:", len(maximum_cap_set))
