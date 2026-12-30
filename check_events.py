"""复核公开视频中的三个事件和时间间隔，不运行控制器。"""

import csv
from decimal import Decimal
from pathlib import Path


def intervals(rows):
    if [row["event"] for row in rows] != ["stopped", "path_clear", "restarted"]:
        raise ValueError("应依次记录停车、通行区清空、起步三个事件")
    if any(row["signal"] != "green" for row in rows):
        raise ValueError("本次实录的三个事件应均为绿灯")
    times = [Decimal(row["sim_time_s"]) for row in rows]
    if not all(t.is_finite() for t in times) or not (0 <= times[0] < times[1] < times[2]):
        raise ValueError("仿真时间应非负且严格递增")
    stop, clear, restart = times
    return clear - stop, restart - clear, restart - stop


if __name__ == "__main__":
    path = Path(__file__).resolve().parent / "data" / "events.csv"
    with path.open(encoding="utf-8-sig", newline="") as source:
        first, second, total = intervals(list(csv.DictReader(source)))
    print(f"停车到通行区清空 {first:.2f} 秒")
    print(f"通行区清空到起步 {second:.2f} 秒")
    print(f"停车到起步共 {total:.2f} 秒")
