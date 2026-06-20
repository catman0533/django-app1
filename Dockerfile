#FROM python:3.12-slim

#ENV PYTHONUNBUFFERED=1

#WORKDIR /app

#COPY requirements.txt requirements.txt

#RUN pip install --upgrade pip
#RUN pip install -r requirements.txt

#COPY mysite .

# модуль 20

FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1

# Отключаем создание виртуальных окружений внутри Docker
ENV POETRY_VIRTUALENVS_CREATE=false

WORKDIR /app

# 1. Сначала устанавливаем сам Poetry в систему
RUN pip install poetry

# 2. Копируем файлы зависимостей Poetry (вместо requirements.txt)
COPY mysite/pyproject.toml mysite/poetry.lock* ./

# 3. Устанавливаем зависимости прямо в систему контейнера
RUN poetry install --no-root --no-interaction --no-ansi

# 4. Копируем весь ваш проект
COPY . .

# 5. Запускаем проект через gunicorn для работы на сервере
RUN pip install gunicorn
CMD ["gunicorn", "mysite.wsgi:application", \
     "--chdir", "mysite", \
     "--bind", "0.0.0.0:8000", \
     "--workers", "3", \
     "--worker-class", "gthread", \
     "--threads", "4",\
     "--timeout", "60"]
