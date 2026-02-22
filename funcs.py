import random
from typing import List, Tuple

def one_iteration_group_stats(
    n_people: int = 50,
    gap_days: int = 14,
    year_days: int = 365,
    seed: int | None = None,
) -> Tuple[int, int, List[int], List[int]]:
    """
    One bootstrap iteration.

    Returns:
        num_groups: total number of clusters
        num_stragglers: number of people in single-person clusters
        cluster_sizes: list of cluster sizes
        birthdays: sorted list of generated day-of-year integers
    """

    rng = random.Random(seed)

    if n_people <= 0:
        return 0, 0, [], []

    # Generate birthdays
    birthdays = sorted(rng.randrange(year_days) for _ in range(n_people))

    # If only one person
    if n_people == 1:
        return 1, 1, [1], birthdays

    # Build clusters
    cluster_sizes = []
    current_size = 1

    for i in range(1, n_people):
        if birthdays[i] - birthdays[i - 1] <= gap_days:
            current_size += 1
        else:
            cluster_sizes.append(current_size)
            current_size = 1

    cluster_sizes.append(current_size)

    # Handle circular wrap-around
    wrap_gap = (birthdays[0] + year_days) - birthdays[-1]
    if wrap_gap <= gap_days and len(cluster_sizes) > 1:
        # Merge first and last clusters
        cluster_sizes[0] += cluster_sizes[-1]
        cluster_sizes.pop()

    num_groups = len(cluster_sizes)
    num_stragglers = sum(1 for size in cluster_sizes if size == 1)

    return num_groups, num_stragglers, cluster_sizes, birthdays