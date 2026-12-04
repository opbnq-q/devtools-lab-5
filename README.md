# geometric_lib

Библиотека для вычисления площади и периметра геометрических фигур.

## Поддерживаемые фигуры
- Круг (`circle.py`)
- Прямоугольник (`rectangle.py`)
- Квадрат (`square.py`)
- Треугольник (`triangle.py`)

## Запуск тестов
Для запуска всех тестов выполните:
```bash
python3 -m unittest discover tests
```

Для запуска тестов конкретной фигуры:
```bash
python3 -m unittest tests/test_circle.py
python3 -m unittest tests/test_rectangle.py
python3 -m unittest tests/test_square.py
python3 -m unittest tests/test_triangle.py
```
