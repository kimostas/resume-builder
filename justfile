# justfile
# Список всех команд: just --list

# Показать доступные команды
default:
    @just --list

# Установить/обновить зависимости по uv.lock
install:
    uv sync

# Запустить dev-сервер с автоперезагрузкой
dev:
    uv run fastapi dev src/resume_builder/main.py

# Прогнать все тесты
test:
    uv run pytest -v

# Прогнать тесты с покрытием (если добавите pytest-cov)
test-cov:
    uv run pytest --cov=src/resume_builder --cov-report=term-missing

# Форматирование и линтинг (если добавите ruff)
lint:
    uv run ruff check src tests
    uv run ruff format src tests