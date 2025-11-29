# Берем официальный образ Python с версией 3.11
FROM python:3.11

# Эти настройки нужны для правильной работы Python в контейнере
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Создаем папку /code внутри контейнера и делаем её рабочей
WORKDIR /code

# Копируем файл с зависимостями в контейнер
COPY requirements.txt /code/

# Обновляем pip и устанавливаем зависимости
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Копируем весь наш проект в контейнер
COPY . /code/