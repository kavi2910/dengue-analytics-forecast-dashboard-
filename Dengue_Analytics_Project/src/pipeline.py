from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

def load_and_clean(csv_path):
    raw = pd.read_csv(csv_path)
    required = {"district", "month", "cases"}
    if not required.issubset(raw.columns):
        raise ValueError(f"CSV must contain columns: {sorted(required)}")

    data = raw.copy()
    original_rows = len(data)
    data["district"] = data["district"].astype(str).str.strip().str.title()
    data["month"] = pd.to_datetime(data["month"], errors="coerce")
    data["cases"] = pd.to_numeric(data["cases"], errors="coerce")

    invalid_dates = int(data["month"].isna().sum())
    missing_cases = int(data["cases"].isna().sum())
    negative_cases = int((data["cases"] < 0).sum())
    duplicates = int(data.duplicated(subset=["district", "month"]).sum())

    # Drop invalid dates and duplicate district-month records.
    data = data.dropna(subset=["district", "month"])
    data = data.sort_values(["district", "month"])
    data = data.drop_duplicates(subset=["district", "month"], keep="last")

    # Negative case counts are invalid; mark them missing.
    data.loc[data["cases"] < 0, "cases"] = np.nan

    # Fill missing monthly counts with the district's median for this teaching dataset.
    # In real work, check the source first; never assume missing means zero.
    data["cases"] = data.groupby("district")["cases"].transform(
        lambda s: s.fillna(s.median())
    )
    data["cases"] = data["cases"].fillna(0).round().astype(int)

    audit = {
        "Raw rows": original_rows,
        "Duplicate district-month rows": duplicates,
        "Missing case values": missing_cases,
        "Negative case values": negative_cases,
        "Invalid month values": invalid_dates,
        "Clean rows": len(data),
    }
    return raw, data, audit

def _feature_frame(series):
    frame = pd.DataFrame({"y": series.values}, index=pd.to_datetime(series.index))
    frame["lag_1"] = frame["y"].shift(1)
    frame["lag_2"] = frame["y"].shift(2)
    frame["lag_3"] = frame["y"].shift(3)
    frame["month_num"] = frame.index.month
    frame["time_index"] = np.arange(len(frame))
    return frame.dropna()

def evaluate_model(clean, district):
    subset = clean[clean["district"] == district].sort_values("month")
    series = subset.set_index("month")["cases"].asfreq("MS")
    if len(series) < 12:
        raise ValueError("At least 12 monthly records are recommended for this demo.")
    frame = _feature_frame(series)
    split = int(len(frame) * 0.8)
    train, test = frame.iloc[:split], frame.iloc[split:]
    if len(test) == 0:
        raise ValueError("Not enough records to create a test set.")
    model = RandomForestRegressor(n_estimators=200, random_state=42, min_samples_leaf=2)
    model.fit(train.drop(columns="y"), train["y"])
    pred = model.predict(test.drop(columns="y"))
    rmse = mean_squared_error(test["y"], pred) ** 0.5
    actual = test["y"].to_numpy()
    nonzero = actual != 0
    mape = float(np.mean(np.abs((actual[nonzero] - pred[nonzero]) / actual[nonzero])) * 100) if nonzero.any() else float("nan")
    return {"rmse": float(rmse), "mape": mape}

def make_forecast(clean, district):
    subset = clean[clean["district"] == district].sort_values("month")
    series = subset.set_index("month")["cases"].asfreq("MS")
    if len(series) < 12:
        raise ValueError("At least 12 monthly records are recommended for this demo.")
    frame = _feature_frame(series)
    model = RandomForestRegressor(n_estimators=200, random_state=42, min_samples_leaf=2)
    model.fit(frame.drop(columns="y"), frame["y"])

    next_month = series.index.max() + pd.offsets.MonthBegin(1)
    recent = series.iloc[-3:].to_numpy()
    x = pd.DataFrame([{
        "lag_1": recent[-1],
        "lag_2": recent[-2],
        "lag_3": recent[-3],
        "month_num": next_month.month,
        "time_index": len(series)
    }])
    return max(0, int(round(model.predict(x)[0])))
