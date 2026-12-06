"""Map source narration beats to the tightened edit."""
QUIET = (
    (2.020, 2.432), (4.419, 4.853), (6.413, 6.830), (8.221, 8.598),
    (10.226, 10.603), (12.201, 12.578), (15.120, 15.603), (18.863, 19.244),
    (22.054, 22.518), (24.382, 24.720), (27.595, 27.960), (29.305, 29.699),
    (33.086, 33.402), (37.641, 38.054), (40.706, 41.056),
    (42.648, 42.976), (45.540, 45.821), (47.911, 48.296),
)
HOLD = .175
def cut_intervals():
    for start, end in QUIET:
        midpoint = (start + end) / 2
        half_cut = (end - start - HOLD) / 2
        yield midpoint - half_cut, midpoint + half_cut


def edited_time(seconds):
    removed = 0
    for a, b in cut_intervals():
        removed += max(0, min(seconds, b) - a)
    return seconds - removed


def picture_time(source):
    removed = 0
    for start, end in QUIET:
        if source < start:
            break
        if source < end:
            return start - removed + (source-start)*HOLD/(end-start)
        removed += end - start - HOLD
    return source - removed


def source_time(picture):
    removed = 0
    for start, end in QUIET:
        elapsed = picture - (start-removed)
        if elapsed < 0:
            break
        if elapsed < HOLD:
            return start + elapsed * (end-start) / HOLD
        removed += end - start - HOLD
    return picture + removed

