"""Timed pose cards and weight shifts for a staged character performance."""


def _ease(value):
    x = min(1.0, max(0.0, value))
    return x*x*(3.0-2.0*x)


def pose_actor(name, position, time, cues, *, weight_shifts=(), **stage_options):
    """Build a stage actor from ordered (onset, bank, duration[, steps]) cues.

    Times and durations are in seconds. Each cue plays once and holds its
    last pose until the next cue. Match one bank's last arm pose to the next
    bank's first pose when they connect in the same shot.

    A weight shift takes (onset, lean radians, attack seconds, recovery
    seconds). Use it for a brief upper-body accent around a planted stance.
    """
    onset, bank, duration, *steps = next(
        (cue for cue in reversed(cues) if time >= cue[0]), cues[0])
    frame_count = steps[0] if steps else 12
    frame = round((frame_count-1)*_ease((time-onset)/duration))

    lean = stage_options.get('lean', 0.0)
    for at, radians, attack, recovery in weight_shifts:
        progress = time-at
        if 0.0 <= progress < attack+recovery:
            amount = (_ease(progress/attack) if progress < attack
                      else 1.0-_ease((progress-attack)/recovery))
            lean += radians*amount
    return {**stage_options, 'card':f'{name}-{bank}-{frame}', 'pos':position, 'lean':lean}
