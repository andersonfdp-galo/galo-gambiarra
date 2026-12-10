"""One local reminder on or after the owner's calendar date."""
from datetime import date
from pathlib import Path
from zoneinfo import ZoneInfo

from core import Result


class DateTrigger:
    def validate(self, config):
        date.fromisoformat(config["date"])
        ZoneInfo(config["timezone"])

    def poll(self, record, now):
        config = record["trigger"]
        if (record["progress"].get("sent") or
                now.astimezone(ZoneInfo(config["timezone"])).date() <
                date.fromisoformat(config["date"])):
            return Result()
        message = f'{record["id"]}\n{record["what"]}\n{record["why"]}\n'
        return Result(
            {Path("NOTICES") / (record["id"] + ".txt"): message.encode()},
            {"sent": True},
            "Local reminder recorded",
        )
