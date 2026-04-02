# ENCAR Korea — Парсер + Лендинг

Тестовое задание: парсинг ENCAR.com и лендинг с карточками автомобилей.

---

## Структура проекта

```
encar-project/
├── backend/
│   ├── scraper.py            # Основной парсер ENCAR
│   ├── scheduler.py          # Планировщик ежедневных обновлений
│   ├── generate_demo_data.py # Генератор демо-данных (для разработки)
│   └── requirements.txt
├── frontend/
│   └── index.html            # Лендинг (single-file, встроенные данные)
├── data/
│   ├── cars.json             # База автомобилей
│   └── meta.json             # Метаданные (дата обновления, кол-во)
└── README.md
```

---

## Парсер (backend/scraper.py)

### Что собирает
- Марка, модель, badge (поколение)
- Год выпуска
- Пробег (км)
- Цена (в KRW и в 만원)
- Фото (первое фото объявления)
- Прямая ссылка на ENCAR

### Хранение данных
Данные сохраняются в **JSON** (`data/cars.json`) — простой формат, не требует БД, легко читается фронтендом и другими инструментами.

```json
[
  {
    "id": "40001234",
    "make": "Hyundai",
    "model": "Tucson",
    "badge": "NX4",
    "year": 2023,
    "mileage": 25000,
    "price_krw": 28500000,
    "price_man": 2850,
    "photo": "https://ci.encar.com/...",
    "url": "https://www.encar.com/dc/dc_cardetailview.do?carid=40001234",
    "scraped_at": "2024-01-15T03:00:00"
  }
]
```

### Ежедневное обновление

**Вариант 1 — Cron (рекомендуется для продакшна):**
```bash
# Добавить в crontab (crontab -e):
0 3 * * * /usr/bin/python3 /path/to/backend/scraper.py
```

**Вариант 2 — Встроенный планировщик:**
```bash
python3 backend/scheduler.py
# Проверяет каждый час, обновляет если данные старше 24ч
```

Скрипт сам определяет необходимость обновления через `meta.json`.  
Принудительное обновление: `python3 backend/scraper.py --force`

### Запуск парсера
```bash
pip install -r backend/requirements.txt
python3 backend/scraper.py
# или для форс-обновления:
python3 backend/scraper.py --force
```

---

## Лендинг (frontend/index.html)

### Возможности
- **Сетка карточек** (auto-fill grid, 1–4 колонки в зависимости от экрана)
- **Карточка**: фото, марка/модель, год, пробег, цена, кнопка на ENCAR
- **Фильтрация**: по марке, году, текстовый поиск
- **Сортировка**: цена ↑/↓, год, пробег
- **Пагинация**: 24 авто на странице
- **Адаптивность**: ПК / планшет / мобильный

### Деплой
Файл `index.html` является самодостаточным — открывается в браузере напрямую или через любой статический хостинг (GitHub Pages, Netlify, Vercel).

**Обновление данных на лендинге:**
```bash
# После парсинга перегенерировать index.html с новыми данными:
python3 backend/generate_landing.py  # (при расширении проекта)
# или настроить CI/CD: парсер → обновить cars.json → пересобрать HTML
```

### Локальный запуск
```bash
# Python
python3 -m http.server 8000 --directory frontend

# Node.js
npx serve frontend
```

---

## Технический стек

| Компонент | Технология |
|-----------|-----------|
| Парсер | Python 3.10+, `requests` |
| Хранение | JSON-файл (`cars.json`) |
| Планировщик | Python `time.sleep` / cron |
| Лендинг | Vanilla HTML/CSS/JS (без фреймворков) |
| Шрифты | Bebas Neue + DM Sans (Google Fonts) |

---

## Примечания

- ENCAR предоставляет публичный REST API (`api.encar.com`) без авторизации — парсер работает через него напрямую
- Для обхода rate-limit выдержана пауза 1с между запросами
- Демо-данные (`generate_demo_data.py`) используются при недоступности сети и воспроизводят структуру реального API
