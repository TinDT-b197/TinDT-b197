import math

# Bảng font pixel 5x7 (mỗi ký tự rộng 5 cột, cao 7 hàng)
FONT_5X7 = {
    'A': ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    'B': ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    'C': ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    'D': ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    'E': ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    'F': ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    'G': ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    'H': ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    'I': ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    'J': ["00111", "00010", "00010", "00010", "10010", "10010", "01100"],
    'K': ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    'L': ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    'M': ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    'N': ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    'O': ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    'P': ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    'Q': ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    'R': ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    'S': ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    'T': ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    'U': ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    'V': ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    'W': ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    'X': ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    'Y': ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    'Z': ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    '0': ["01110", "10011", "10101", "10101", "11001", "10001", "01110"],
    '1': ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    '2': ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    '3': ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    '4': ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    '5': ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    '6': ["01110", "10000", "10000", "11110", "10001", "10001", "01110"],
    '7': ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    '8': ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    '9': ["01110", "10001", "10001", "01111", "00001", "00001", "01110"],
    ' ': ["000", "000", "000", "000", "000", "000", "000"],
    '!': ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
    '<': ["00010", "00100", "01000", "10000", "01000", "00100", "00010"],
    '>': ["01000", "00100", "00010", "00001", "00010", "00100", "01000"],
    '/': ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    '-': ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    '_': ["00000", "00000", "00000", "00000", "00000", "00000", "11111"],
    '+': ["00000", "00100", "00100", "11111", "00100", "00100", "00000"],
}

def text_to_targets(text, cols=52, rows=7):
    text = text.upper()
    char_grids = [FONT_5X7.get(c, FONT_5X7[' ']) for c in text]
    
    # Tính tổng chiều rộng (mỗi ký tự cách nhau 1 cột trống)
    total_width = sum(len(g[0]) for g in char_grids) + max(0, len(char_grids) - 1)
    if total_width > cols:
        raise ValueError(f"Chuỗi quá dài ({total_width} cột > {cols} cột tối đa). Hãy nhập tối đa ~8 ký tự!")

    # Căn giữa chữ trên lưới
    start_col = (cols - total_width) // 2
    targets = []
    curr_col = start_col

    for grid in char_grids:
        w = len(grid[0])
        for c in range(w):
            # Đi ziczac theo cột để đường đi của rắn mượt nhất
            row_iter = range(rows) if c % 2 == 0 else reversed(range(rows))
            for r in row_iter:
                if grid[r][c] == '1':
                    targets.append((curr_col + c, r))
        curr_col += w + 1
    return targets

def build_snake_path(targets, cols=52, rows=7):
    # Bắt đầu từ góc trên bên trái (0, 0)
    path = [(0, 0)]
    curr_x, curr_y = 0, 0

    for tx, ty in targets:
        while curr_x != tx:
            curr_x += 1 if tx > curr_x else -1
            path.append((curr_x, curr_y))
        while curr_y != ty:
            curr_y += 1 if ty > curr_y else -1
            path.append((curr_x, curr_y))

    # Chạy thoát ra khỏi mép phải sau khi ăn xong chữ
    while curr_x < cols + 6:
        curr_x += 1
        path.append((curr_x, curr_y))
    return path

def generate_svg(text, filename="custom-snake.svg", step_duration=0.07):
    cols, rows = 52, 7
    cell_size = 12
    gap = 3
    step = cell_size + gap
    pad = 15

    width = cols * step - gap + pad * 2
    height = rows * step - gap + pad * 2

    targets = text_to_targets(text, cols, rows)
    target_set = set(targets)
    path = build_snake_path(targets, cols, rows)

    # Ghi nhận thời điểm đầu rắn chạm vào từng ô mục tiêu
    eat_step = {}
    for idx, pos in enumerate(path):
        if pos in target_set and pos not in eat_step:
            eat_step[pos] = idx

    total_steps = len(path)
    total_time = round(total_steps * step_duration, 2)
    snake_len = 5  # Độ dài thân rắn (5 đốt)

    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        '<style>',
        '  :root { --bg: #ebedf0; --target: #40c463; --eaten: #9be9a8; --snake: #6f42c1; }',
        '  @media (prefers-color-scheme: dark) {',
        '    :root { --bg: #161b22; --target: #39d353; --eaten: #0e4429; --snake: #a371f7; }',
        '  }',
        '  .cell { fill: var(--bg); rx: 2.5px; ry: 2.5px; }',
        '  .target { fill: var(--target); }',
        '  .snake { fill: var(--snake); rx: 3.5px; ry: 3.5px; }',
        '</style>'
    ]

    # 1. Vẽ lưới 7x52 và hiệu ứng đổi màu ô khi bị rắn ăn
    for r in range(rows):
        for c in range(cols):
            x = pad + c * step
            y = pad + r * step
            if (c, r) in eat_step:
                t_pct = eat_step[(c, r)] / total_steps
                t_before = max(0.0, t_pct - 0.001)
                t_end = 0.96
                svg_lines.append(
                    f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" class="cell target">'
                    f'<animate attributeName="fill" '
                    f'values="var(--target);var(--target);var(--eaten);var(--eaten);var(--target)" '
                    f'keyTimes="0;{t_before:.4f};{t_pct:.4f};{t_end:.4f};1" '
                    f'dur="{total_time}s" repeatCount="indefinite" />'
                    f'</rect>'
                )
            else:
                svg_lines.append(
                    f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" class="cell" />'
                )

    # 2. Vẽ các đốt của con rắn di chuyển theo quỹ đạo path
    key_times = ";".join(f"{i / (total_steps - 1):.4f}" for i in range(total_steps))

    for seg in range(snake_len):
        # Đốt phía sau đi trễ hơn đầu rắn `seg` bước
        seg_path = [path[max(0, i - seg)] for i in range(total_steps)]
        xs = ";".join(str(pad + p[0] * step) for p in seg_path)
        ys = ";".join(str(pad + p[1] * step) for p in seg_path)
        opacity = round(1.0 - seg * 0.14, 2)

        svg_lines.append(
            f'<rect width="{cell_size}" height="{cell_size}" class="snake" opacity="{opacity}">'
            f'<animate attributeName="x" values="{xs}" keyTimes="{key_times}" calcMode="discrete" dur="{total_time}s" repeatCount="indefinite" />'
            f'<animate attributeName="y" values="{ys}" keyTimes="{key_times}" calcMode="discrete" dur="{total_time}s" repeatCount="indefinite" />'
            f'</rect>'
        )

    svg_lines.append('</svg>')

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(svg_lines))
    print(f"Đã tạo thành công file '{filename}' cho chữ: '{text}'")

if __name__ == "__main__":
    user_text = input("Nhập chữ muốn rắn chạy theo (tối đa ~8 ký tự, VD: TINDT): ").strip()
    if not user_text:
        user_text = "TINDT"
    generate_svg(user_text, "github-snake-custom.svg")
