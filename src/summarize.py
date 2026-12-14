"""Build anonymous group counts from three local Fit.ly tables."""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"


def summarize(folder):
    def read(name, columns):
        return pd.read_csv(folder / f"da_fitly_{name}.csv", usecols=columns)

    accounts = read("account_info", ["customer_id", "plan", "churn_status"])
    tickets = read("customer_support", ["user_id", "resolution_time_hours"])
    events = read("user_activity", ["user_id"])
    accounts["user_id"] = accounts.customer_id.str.strip().str.extract(
        r"^C(\d+)$", expand=False
    ).astype(int)
    if not accounts.user_id.is_unique:
        raise ValueError("Duplicate account key")
    for table in (tickets, events):
        if not table.user_id.isin(accounts.user_id).all():
            raise ValueError("Missing or unmatched user ID")
    if not tickets.resolution_time_hours.between(0, float("inf"), inclusive="neither").all():
        raise ValueError("Expected positive, finite resolution hours")
    status = accounts.churn_status.astype("string").str.strip().str.upper().fillna("")
    if not status.isin(["Y", ""]).all():
        raise ValueError("Review the status definition before proceeding")
    accounts["flag"] = status.eq("Y").astype(int)
    accounts["plan"] = accounts.plan.str.strip().str.title()
    if not accounts.plan.isin(["Free", "Basic", "Pro", "Enterprise"]).all():
        raise ValueError("Unknown plan")

    # Joining the two transaction tables directly would multiply rows.
    users = accounts.set_index("user_id")
    users["hours"] = tickets.groupby("user_id").resolution_time_hours.mean()
    users["events"] = events.groupby("user_id").size().reindex(users.index, fill_value=0)
    contacted = users.dropna(subset=["hours"])
    paid = contacted[contacted.plan != "Free"]

    def counts(frame, key, label):
        result = frame.groupby(key, observed=True).flag.agg(flagged="sum", accounts="size")
        result.index.name = "segment"
        return result.reset_index().assign(comparison=label)

    def speed(frame, cutoff=12):
        return frame.hours.gt(cutoff).map({True: f">{cutoff}h", False: f"<={cutoff}h"})

    activity = contacted.events.gt(0).map({True: "Recorded", False: "None"})
    groups = [
        counts(users, users.plan, "Plan"),
        counts(users, users.events.clip(upper=3).astype(str).replace("3", "3+"), "Events"),
        counts(contacted, activity + " / " + speed(contacted), "Activity and support"),
        counts(paid, speed(paid), "Paid support"),
    ]
    for cutoff in (8, 12, 16):
        groups.append(counts(contacted, speed(contacted, cutoff), f"Support {cutoff}h"))
    return pd.concat(groups, ignore_index=True)[["comparison", "segment", "flagged", "accounts"]]


if __name__ == "__main__":
    summarize(DATA / "raw").to_csv(DATA / "summary.csv", index=False)
