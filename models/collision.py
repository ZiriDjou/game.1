def move_x(rect, dx, solids):
    """Move a rectangle sideways. Stops it at any solid rectangle in the way.
    Returns True if something blocked it."""
    rect.x += dx
    for solid in solids:
        if rect.colliderect(solid):
            if dx > 0:
                rect.right = solid.left
            elif dx < 0:
                rect.left = solid.right
            return True
    return False