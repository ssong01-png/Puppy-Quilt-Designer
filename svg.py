def export_svg(pieces, width, height, filename):
    with open(filename, "w", encoding="utf-8")as f:
        f.write(
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}">\n'
        )
        
        for i in pieces:
            r,g,b = map(int, i.color)
            f.write(
                f'<rect x="{i.x}" y="{i.y}" '
                f'width="{i.width}" height="{i.height}" '
                f'fill="rgb({r},{g},{b})" '
                f'stroke="black" stroke-width="0.3"/>\n'
            )
            
        f.write("</svg>")
            
    print("SVG saved to:", filename)
    print("Exported pieces:", len(pieces))