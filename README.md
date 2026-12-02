# hotel-cancellations

## Данные

Датасет: [Hotel Booking Demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)
(Kaggle). Файлы данных в репозиторий не включены.

Чтобы скачать их, выполните из корня проекта:

```bash
    python3 src/download_data.py
```

Файл появится в `data/raw/hotel_bookings.csv`.

## Запуск проекта

```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python3 src/download_data.py
```
Затем откройте ноутбуки из папки `notebooks/` по порядку.

## Допущения

- `reservation_status` и `reservation_status_date` удалены (утечка).
- Пропуски: `agent`, `company` = 0 («нет»), `country` = "Unknown", `children` = 0.
- Дубликаты (32 252) удалены, т.к. в данных нет ID брони. Доля отмен упала
  с 37.0% до 27.3%; если часть дубликатов — реальные разные брони, результаты
  относятся к очищенной выборке.
- No-Show (1 207) считаются отменами (так закодирован `is_canceled`).
- `adr < 0` (1 строка) удалена; `adr = 0` при наличии гостей оставлен.
- 180 броней без гостей удалены (причина неизвестна).