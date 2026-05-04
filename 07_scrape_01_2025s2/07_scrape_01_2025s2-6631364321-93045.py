from pathlib import Path

from bs4 import BeautifulSoup


def _load_soup(file_path: str) -> BeautifulSoup:
    path = Path(file_path)
    return BeautifulSoup(path.read_text(encoding="utf-8"), "lxml")


def _iter_calendar_days(soup: BeautifulSoup):
    root = soup.find("div", id="print_div1")
    if root is None:
        return
    for title_el in root.find_all("div", class_="bud-month-title"):
        block = title_el.find_next_sibling("div")
        if block is None:
            continue
        for day_el in block.find_all("div", class_="bud-day", recursive=False):
            cols = day_el.find_all("div", class_="bud-day-col", recursive=False)
            if len(cols) < 2:
                continue
            date_line = cols[0].get_text(strip=True)
            note_el = cols[2] if len(cols) > 2 else None
            yield date_line, note_el


def _weekday_thai(date_line: str) -> str | None:
    """Parse leading 'วัน{weekday}ที่ ...' and return weekday name only."""
    prefix = "วัน"
    if not date_line.startswith(prefix) or "ที่" not in date_line:
        return None
    rest = date_line[len(prefix) :]
    return rest.split("ที่", 1)[0].strip() or None


def Q1(file_path):
    order = ["จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์", "อาทิตย์"]
    idx = {w: i for i, w in enumerate(order)}
    counts = [0] * 7
    soup = _load_soup(file_path)
    for date_line, _ in _iter_calendar_days(soup):
        w = _weekday_thai(date_line)
        if w in idx:
            counts[idx[w]] += 1
    return counts


def Q2(file_path):
    soup = _load_soup(file_path)
    for date_line, note_el in _iter_calendar_days(soup):
        if note_el is None:
            continue
        if "วิสาขบูชา" in note_el.get_text():
            return date_line
        for a in note_el.find_all("a"):
            title = a.get("title") or ""
            if "วิสาขบูชา" in title:
                return date_line
    return ""


exec(input().strip())
