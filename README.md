# Лабораторная работа 1: Git и CI/CD на GitHub Actions

Пример системы непрерывной интеграции и доставки (CI/CD) на базе
GitHub Actions на проекте расчёта рейтинга студентов.

## Структура проекта

```
rating
├── .github/workflows/github-actions-testing.yml   # CI-пайплайн
├── data
│   ├── data.txt                                    # данные для текстового формата
│   └── data.xml                                    # данные для XML (вариант 5)
├── src                                             # исходный код
│   ├── CalcRating.py
│   ├── DataReader.py
│   ├── TextDataReader.py
│   ├── XmlDataReader.py
│   ├── Types.py
│   └── main.py
├── test                                            # модульные тесты
│   ├── test_CalcRating.py
│   ├── test_TextDataReader.py
│   ├── test_XmlDataReader.py
│   └── test_main.py
├── requirements.txt
└── README.md
```

## Запуск локально

```bash
pip install -r requirements.txt
pycodestyle src test
pytest test
python src/main.py -p data/data.txt
```

## Описание

Программа читает оценки студентов, считает средний балл (рейтинг) по каждому
студенту и выводит результат. Чтение данных реализовано через абстракцию
`DataReader`, что позволяет добавлять новые форматы (JSON / YAML / XML).

## Персональный вариант 5 — XML

Добавлен класс `XmlDataReader`, наследующий абстрактный `DataReader`. Он читает
файл `data/data.xml` формата:

```xml
<students>
  <student name="Иванов">
    <subject name="Математика">80</subject>
    ...
  </student>
</students>
```

Ограничение варианта: все баллы в данных не менее 76. Для запуска вместо
текстового reader в `main.py` замените `TextDataReader()` на `XmlDataReader()` и
передайте путь к `data/data.xml`.

## Задание варианта — первая квартиль рейтингов

Программа определяет и выводит на экран всех студентов, чей рейтинг попадает в
первую квартиль распределения по рейтингам. Первая квартиль `Q1` — это 25-й
процентиль множества значений рейтингов; в первую квартиль попадают студенты с
рейтингом `<= Q1`.

Реализация в `CalcRating`:
- `first_quartile()` — считает `Q1` через `statistics.quantiles(..., n=4,
  method="inclusive")`;
- `students_in_first_quartile()` — возвращает список студентов с рейтингом
  `<= Q1`.

`main.py` печатает `Q1` и список таких студентов. Логика покрыта тестом
`test_students_in_first_quartile`.

## UML-диаграмма классов

```mermaid
classDiagram
    class DataReader {
        <<abstract>>
        +read(path: str) DataType
    }
    class TextDataReader {
        +read(path: str) DataType
    }
    class XmlDataReader {
        +read(path: str) DataType
    }
    class CalcRating {
        -data: DataType
        -rating: RatingType
        +calc() RatingType
    }
    DataReader <|-- TextDataReader
    DataReader <|-- XmlDataReader
    CalcRating --> DataReader : использует данные
```
