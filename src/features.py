import pandas as pd

# Метеорологические сезоны для северного полушария (отели в Португалии)
SEASON_BY_MONTH = {
    "December": "winter", "January": "winter", "February": "winter",
    "March": "spring", "April": "spring", "May": "spring",
    "June": "summer", "July": "summer", "August": "summer",
    "September": "autumn", "October": "autumn", "November": "autumn",
}

# Признаки, которые не используем в модели, и причины
EXCLUDED_FROM_MODEL = {
    "required_car_parking_spaces": "утечка через процесс записи: среди 5 798 броней с парковкой почти нет отмен",
    "total_of_special_requests": "возможно накапливается после создания брони",
    "arrival_date_year": "данные только за 2015-2017, не обобщается на будущее",
    "deposit_type": "артефакт данных (Non Refund: 95% отмен), нулевой прирост качества",
    "arrival_season": "нулевой прирост качества, дублирует месяц",
}

def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """Новые признаки. Только построчные вычисления, без статистики по данным."""
    df = df.copy()

    df["total_nights"] = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]
    df["total_guests"] = df["adults"] + df["children"] + df["babies"]

    # agent и company хранят номера (ID), а не количества
    df["has_agent"] = (df["agent"] > 0).astype(int)
    df["has_company"] = (df["company"] > 0).astype(int)
    df = df.drop(columns=["agent", "company"])

    # Сезон заезда
    df["arrival_season"] = df["arrival_date_month"].map(SEASON_BY_MONTH)
    if df["arrival_season"].isnull().any():
        raise ValueError("В arrival_date_month есть месяц, которого нет в SEASON_BY_MONTH")

    return df