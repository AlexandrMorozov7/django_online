

## Установка и запуск:
1. docker-compose up
2. Открыть http://localhost:8000

## Функционал:
- Каталог товаров
- Карточки товаров
- Корзина покупок
- Расчет стоимости

## Создание тестового администратора:

```bash
docker-compose exec web python manage.py createsuperuser --username=admin --email=admin@example.com
##  http://localhost:8000/admin  (Перейти после ввода пароля и запуска контейнера docker)

## Создание тестовых товаров:

```bash
docker-compose exec web python manage.py create_test_data



## Установка БЕЗ Docker:

1. **Установите зависимости:**
```bash
pip install -r requirements.txt
