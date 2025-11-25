# Тестовое задание для стажировки Avito

## Описание проекта
### Автоматизированные тесты для микросервиса объявлений Avito QA Internship.
### Если честно, то это задание почти полностью AI-generated, так как у меня не хватает знаний, оно запустилось, я старался максимально вникнуть в суть задания, все возможные действия, которые мог сделать сам, я старался делать сам.

## Функциональность API

Микросервис предоставляет следующие endpoints:

- **Создание объявления** - `POST /api/1/item`
- **Получение объявления по ID** - `GET /api/1/item/{id}`
- **Получение всех объявлений продавца** - `GET /api/1/{sellerID}/item`
- **Получение статистики** - `GET /api/1/statistic/{id}` и `GET /api/2/statistic/{id}`
- **Удаление объявления** - `DELETE /api/2/item/{id}`

## Установка и запуск
### Склонируйте репозиторий
```git clone https://github.com/RaILIsH/avito-qa-assignment-autumn-2025.git```

```cd task-2```
### Удобнее всего было запускать в virtual environment
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest tests/ -v
```

