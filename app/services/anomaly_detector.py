from datetime import datetime

def detect_anomalies(df):

    anomalies = {}

    if "resolution_time_hrs" in df.columns:

        threshold = (
            df["resolution_time_hrs"].mean()
            + 2 * df["resolution_time_hrs"].std()
        )

        anomalies["long_resolution"] = df[
            df["resolution_time_hrs"] > threshold
        ].fillna("").to_dict("records")

    if all(
        col in df.columns
        for col in ["priority","status","created_at"]
    ):

        age_hours = (
            datetime.now() - df["created_at"]
        ).dt.total_seconds() / 3600

        anomalies["old_high_priority"] = df[
            (df["priority"].isin(["High","Critical"]))
            &
            (df["status"] != "Resolved")
            &
            (age_hours > 24)
        ].fillna("").to_dict("records")

    return anomalies