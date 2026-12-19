#!/usr/bin/env python3
"""Generate strictly in-bounds GitHub contribution snake SVGs (light & dark).

Unlike Platane/snk, every single snake step stays strictly inside the
[0..cols-1] x [0..6] contribution grid — never stepping outside the cells.
Uses only Python's standard library.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from collections import deque
from pathlib import Path

USER = os.environ.get("GITHUB_USER", "Jelly-RayTian")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_DIR = Path(os.environ.get("OUT_DIR", "dist"))

THEMES = {
    "light": {
        "file": "github-contribution-grid-snake.svg",
        "bg": "#f8fafc",
        "border": "#e2e8f0",
        "dots": ["#e2e8f0", "#bfdbfe", "#60a5fa", "#2563eb", "#1e40af"],
        "snake": ["#1d4ed8", "#2563eb", "#3b82f6", "#60a5fa"],
        "bar_bg": "#e2e8f0",
        "bar_fg": "#2563eb",
    },
    "dark": {
        "file": "github-contribution-grid-snake-dark.svg",
        "bg": "#161b22",
        "border": "#30363d",
        "dots": ["#21262d", "#1e3a5f", "#2563eb", "#60a5fa", "#93c5fd"],
        "snake": ["#7cc4ff", "#60a5fa", "#3b82f6", "#2563eb"],
        "bar_bg": "#21262d",
        "bar_fg": "#7cc4ff",
    },
}

LEVEL_MAP = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}


def fetch_grid_graphql(user: str, token: str) -> list[list[int]]:
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            weeks {
              contributionDays {
                weekday
                contributionLevel
              }
            }
          }
        }
      }
    }
    """
    payload = json.dumps({"query": query, "variables": {"login": user}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "ray-snake-generator",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    cols = len(weeks)
    grid = [[0] * 7 for _ in range(cols)]
    for x, w in enumerate(weeks):
        for d in w["contributionDays"]:
            y = int(d["weekday"])
            lvl = LEVEL_MAP.get(d["contributionLevel"], 0)
            grid[x][y] = lvl
    return grid


def fetch_grid_html(user: str) -> list[list[int]]:
    req = urllib.request.Request(
        f"https://github.com/users/{user}/contributions",
        headers={"User-Agent": "ray-snake-generator"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        html = resp.read().decode("utf-8", errors="ignore")
    # Match td cells with data-date and data-level
    cells = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', html)
    if not cells:
        cells = re.findall(r'data-level="(\d)"[^>]*data-date="(\d{4}-\d{2}-\d{2})"', html)
        cells = [(d, l) for l, d in cells]
    cells.sort(key=lambda t: t[0])
    if not cells:
        raise RuntimeError("Could not parse contributions from GitHub HTML")
    # Build columns of 7 days (Sunday=0..Saturday=6)
    from datetime import date

    weeks: list[list[int]] = []
    cur = [0] * 7
    started = False
    for ds, lvl_s in cells:
        y, m, d = [int(p) for p in ds.split("-")]
        wd = (date(y, m, d).weekday() + 1) % 7  # Sun=0..Sat=6
        if started and wd == 0:
            weeks.append(cur)
            cur = [0] * 7
        started = True
        cur[wd] = int(lvl_s)
    if started:
        weeks.append(cur)
    return weeks


def fetch_grid(user: str, token: str) -> list[list[int]]:
    if token:
        try:
            return fetch_grid_graphql(user, token)
        except Exception as e:
            print(f"GraphQL failed ({e}), falling back to public HTML...", file=sys.stderr)
    return fetch_grid_html(user)


def bfs_path(
    start: tuple[int, int],
    targets: set[tuple[int, int]],
    blocked: set[tuple[int, int]],
    cols: int,
    rows: int = 7,
) -> list[tuple[int, int]] | None:
    q: deque[tuple[int, int]] = deque([start])
    prev: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
    while q:
        x, y = q.popleft()
        if (x, y) in targets and (x, y) != start:
            path = []
            cur: tuple[int, int] | None = (x, y)
            while cur is not None and cur != start:
                path.append(cur)
                cur = prev[cur]
            path.reverse()
            return path
        # Prefer horizontal then vertical for sleek movement
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < cols and 0 <= ny < rows and (nx, ny) not in prev and (nx, ny) not in blocked:
                prev[(nx, ny)] = (x, y)
                q.append((nx, ny))
    return None


def compute_snake_frames(grid: list[list[int]], snake_len: int = 4) -> tuple[list[list[tuple[int, int]]], dict[tuple[int, int], int]]:
    cols = len(grid)
    rows = 7
    food: set[tuple[int, int]] = {
        (x, y) for x in range(cols) for y in range(rows) if grid[x][y] > 0
    }

    # Start near the leftmost active region (or left edge) so the snake gets into action quickly
    min_x = min((x for x, _ in food), default=0)
    start_x = max(snake_len - 1, min(min_x, cols - 1) - 6)
    if start_x < snake_len - 1:
        start_x = snake_len - 1
    body: list[tuple[int, int]] = [(start_x - i, 3) for i in range(snake_len)]

    frames: list[list[tuple[int, int]]] = [list(body)]
    eaten_at: dict[tuple[int, int], int] = {}

    if body[0] in food:
        food.remove(body[0])
        eaten_at[body[0]] = 0

    def step_to(nxt: tuple[int, int]) -> None:
        nonlocal body
        assert 0 <= nxt[0] < cols and 0 <= nxt[1] < rows, f"Out of bounds step: {nxt}"
        body = [nxt] + body[:-1]
        frames.append(list(body))
        if nxt in food:
            food.remove(nxt)
            eaten_at[nxt] = len(frames) - 1

    # Greedily hunt nearest colored cell strictly inside [0..cols-1] x [0..6]
    max_steps = 1200
    while food and len(frames) < max_steps:
        # Avoid body except tail tip (which moves away)
        blocked = set(body[:-1])
        path = bfs_path(body[0], food, blocked, cols, rows)
        if path is None:
            # Relax body block (only avoid neck) so we never get stuck in a 7-row corridor
            path = bfs_path(body[0], food, {body[1]}, cols, rows)
        if path is None:
            path = bfs_path(body[0], food, set(), cols, rows)
        if not path:
            break
        for nxt in path:
            step_to(nxt)
            if len(frames) >= max_steps:
                break

    # Add a short smooth cruise back inside bounds before looping cleanly
    for _ in range(4):
        hx, hy = body[0]
        moved = False
        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nx, ny = hx + dx, hy + dy
            if 0 <= nx < cols and 0 <= ny < rows and (nx, ny) not in set(body[:-1]):
                step_to((nx, ny))
                moved = True
                break
        if not moved:
            break

    # Final strict bounds assertion
    for f in frames:
        for sx, sy in f:
            assert 0 <= sx < cols and 0 <= sy < rows, f"Snake stepped out of bounds: {(sx, sy)}"

    return frames, eaten_at


def render_svg(
    grid: list[list[int]],
    frames: list[list[tuple[int, int]]],
    eaten_at: dict[tuple[int, int], int],
    theme: dict,
) -> str:
    cols = len(grid)
    rows = 7
    cell = 12
    gap = 4
    pitch = cell + gap
    pad_x = 22
    pad_top = 20
    pad_bottom = 26

    grid_w = cols * pitch - gap
    grid_h = rows * pitch - gap
    width = grid_w + pad_x * 2
    height = grid_h + pad_top + pad_bottom + 10

    n_frames = len(frames)
    # Crisp, lively speed (~85ms per step, bounded between 8s and 24s)
    duration = max(8.0, min(24.0, n_frames * 0.09))
    snake_len = len(frames[0])

    css_parts: list[str] = []

    # Animate each snake segment via CSS translate keyframes
    for seg in range(snake_len):
        kf_lines = []
        last_pos = None
        for idx, frame in enumerate(frames):
            pos = frame[seg]
            pct = (idx / max(1, n_frames - 1)) * 100.0
            if pos != last_pos or idx == 0 or idx == n_frames - 1:
                px = pad_x + pos[0] * pitch
                py = pad_top + pos[1] * pitch
                kf_lines.append(f"{pct:.2f}%{{transform:translate({px}px,{py}px)}}")
                last_pos = pos
        css_parts.append(f"@keyframes s{seg}{{{''.join(kf_lines)}}}")
        css_parts.append(f".s{seg}{{animation:s{seg} {duration:.2f}s linear infinite}}")

    # Animate eaten cells turning from contribution color to empty dot color
    cell_classes: dict[tuple[int, int], str] = {}
    for idx_c, ((cx, cy), eat_frame) in enumerate(sorted(eaten_at.items())):
        lvl = grid[cx][cy]
        orig_color = theme["dots"][lvl]
        empty_color = theme["dots"][0]
        p_eat = (eat_frame / max(1, n_frames - 1)) * 100.0
        p_before = max(0.0, p_eat - 0.15)
        cname = f"c{idx_c}"
        cell_classes[(cx, cy)] = cname
        css_parts.append(
            f"@keyframes {cname}{{0%,{p_before:.2f}%{{fill:{orig_color}}}"
            f"{p_eat:.2f}%,98%{{fill:{empty_color}}}100%{{fill:{orig_color}}}}}"
            f".{cname}{{animation:{cname} {duration:.2f}s linear infinite}}"
        )

    # Bottom progress bar animation
    css_parts.append(
        f"@keyframes prog{{0%{{transform:scaleX(0)}}96%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}"
        f".prog{{transform-origin:{pad_x}px 0;animation:prog {duration:.2f}s linear infinite}}"
    )

    # Render grid cells
    rect_els: list[str] = []
    for x in range(cols):
        for y in range(rows):
            lvl = grid[x][y]
            rx = pad_x + x * pitch
            ry = pad_top + y * pitch
            color = theme["dots"][lvl]
            cls = f' class="{cell_classes[(x, y)]}"' if (x, y) in cell_classes else ""
            rect_els.append(f'<rect x="{rx}" y="{ry}" width="{cell}" height="{cell}" rx="2.5" fill="{color}"{cls}/>')

    # Render snake segments (tail first so head draws on top)
    snake_els: list[str] = []
    sizes = [12, 11, 10, 9]
    radii = [3.5, 3.2, 3.0, 2.8]
    for seg in range(snake_len - 1, -1, -1):
        sz = sizes[min(seg, len(sizes) - 1)]
        offset = (cell - sz) / 2.0
        r = radii[min(seg, len(radii) - 1)]
        col = theme["snake"][min(seg, len(theme["snake"]) - 1)]
        snake_els.append(
            f'<rect class="s{seg}" x="{offset:.1f}" y="{offset:.1f}" width="{sz}" height="{sz}" rx="{r}" fill="{col}"/>'
        )

    bar_y = pad_top + grid_h + 14
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'role="img" aria-label="GitHub contribution snake strictly inside the grid">\n'
        f'<style>{"".join(css_parts)}</style>\n'
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="12" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="1.2"/>\n'
        f'{"".join(rect_els)}\n'
        f'{"".join(snake_els)}\n'
        f'<rect x="{pad_x}" y="{bar_y}" width="{grid_w}" height="4" rx="2" fill="{theme["bar_bg"]}"/>\n'
        f'<rect class="prog" x="{pad_x}" y="{bar_y}" width="{grid_w}" height="4" rx="2" fill="{theme["bar_fg"]}"/>\n'
        f'</svg>\n'
    )


def main() -> None:
    grid = fetch_grid(USER, TOKEN)
    frames, eaten_at = compute_snake_frames(grid, snake_len=4)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        svg = render_svg(grid, frames, eaten_at, theme)
        out_path = OUT_DIR / theme["file"]
        out_path.write_text(svg, encoding="utf-8")
        print(f"Wrote {out_path} ({len(frames)} frames, {len(eaten_at)} eaten cells, 0 out-of-bounds)")


if __name__ == "__main__":
    main()
