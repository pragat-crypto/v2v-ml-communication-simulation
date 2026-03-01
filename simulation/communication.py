import math

# Communication Parameters
TX_POWER = 20        # dBm
RX_THRESHOLD = -90   # Minimum signal required
COMM_RANGE = 300     # meters

def distance(v1, v2):
    """Calculate distance between two vehicles"""
    return abs(v1.position - v2.position)

def path_loss(d):
    """Free Space Path Loss Model"""
    if d <= 0:
        return 0
    return 20 * math.log10(d) + 32.44

def received_power(d):
    """Calculate received signal power"""
    return TX_POWER - path_loss(d)

def packet_success(sender, receiver):
    """
    More realistic V2V packet success model
    Includes noise and probabilistic packet loss
    """
    d = distance(sender, receiver)

    # Calculate received power even if far (more realistic)
    pr = received_power(d)

    # Add Gaussian noise (real wireless environment)
    import random
    noise = random.gauss(0, 2)  # mean=0, std=2 dB
    pr_noisy = pr + noise

    # Hard range cutoff (physical limitation)
    if d > COMM_RANGE:
        return 0, d, pr_noisy

    # Probabilistic success (NOT deterministic anymore)
    if pr_noisy >= RX_THRESHOLD:
        # Even strong signals can fail sometimes (interference)
        success_prob = 0.95
    else:
        # Weak signals sometimes still succeed
        success_prob = 0.2

    success = 1 if random.random() < success_prob else 0

    return success, d, pr_noisy