#!/bin/bash
# run_tests.sh

echo "Запуск unit-тестов..."
pytest tests/unit/ -v

echo "Запуск интеграционных тестов..."  
pytest tests/integration/ -v

echo "Генерация отчета о покрытии..."
pytest --cov=modules --cov-report=html --cov-report=term-missing