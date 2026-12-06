import numpy as np


def validate(pixels, pieces, max_pieces, max_colors, min_size=8):

    height, width = pixels.shape[:2]

    coverage = np.zeros((height, width), dtype=int)

    # Count actual colors
    unique_colors = set(
        tuple(map(int, i.color)) for i in pieces
    )

    # Check piece count
    piece_valid = len(pieces) <= max_pieces

    # Check color count
    color_valid = len(unique_colors) <= max_colors

    # Check minimum size
    size_valid = True

    # Check boundaries
    boundary_valid = True

    for i in pieces:

        if i.width < min_size or i.height < min_size:
            size_valid = False

        if (
            i.x < 0 or i.y < 0
            or i.width <= 0 or i.height <= 0
            or i.x + i.width > width
            or i.y + i.height > height
        ):
            boundary_valid = False
            continue

        coverage[
            i.y:i.y + i.height,
            i.x:i.x + i.width
        ] += 1

    # Check overlap
    overlap_valid = np.all(coverage <= 1)

    # Check coverage
    coverage_valid = np.all(coverage >= 1)

    # Print validation results
    print("\n--- Design Validation ---")
    print("Piece count:", piece_valid)
    print("Color count:", color_valid)
    print("Minimum size:", size_valid)
    print("Boundary:", boundary_valid)
    print("No overlap:", overlap_valid)
    print("Full coverage:", coverage_valid)

    valid = all([
        piece_valid,
        color_valid,
        size_valid,
        boundary_valid,
        overlap_valid,
        coverage_valid
    ])

    print("Valid design:", valid)

    return valid
