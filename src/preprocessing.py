import pandas as pd

# Колонки, которые содержат ответ или появляются после события (утечка данных)
LEAKAGE_COLUMNS = ["reservation_status", "reservation_status_date"]
POST_BOOKING_COLUMNS = ["assigned_room_type", "booking_changes"]      # неизвестны в момент брони

# Чем заполняем пропуски. Это константы, которые мы выбрали сами,
# а не числа, посчитанные по данным, поэтому утечки нет.
FILL_VALUES = {
    "agent": 0,          # 0 = «без агента» (настоящие ID начинаются с 1)
    "company": 0,        # 0 = «без компании» (настоящие ID начинаются с 6)
    "country": "Unknown",
    "children": 0,
}


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Очистка данных. Только фиксированные правила, без статистики по данным."""
    df = df.copy()

    # 1. Удаляем колонки с утечкой
    df = df.drop(columns=LEAKAGE_COLUMNS + POST_BOOKING_COLUMNS)

    # 2. Заполняем пропуски константами
    df = df.fillna(FILL_VALUES)
    df[["agent", "company", "children"]] = df[["agent", "company", "children"]].astype(int)

    # 3. Убираем ошибки: отрицательная цена невозможна
    df = df[df["adr"] >= 0]

        # 4. Убираем брони без гостей
    guests = df["adults"] + df["children"] + df["babies"]
    df = df[guests > 0]

    # 5. Убираем брони с нулём ночей (все с adr = 0, отмен 4% против 28% в целом)
    nights = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]
    df = df[nights > 0]

    # 6. Удаляем дубликаты (после удаления колонок утечки)
    df = df.drop_duplicates()

    return df.reset_index(drop=True)