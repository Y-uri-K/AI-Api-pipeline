
# Аналитик данных: Анализ военного вооружения

Этот проект предназначен для анализа данных о военных системах вооружения с использованием LLM (Large Language Model) на базе **Xiaomi Mimo v2.5-pro**.

На вход подаётся CSV-файл с характеристиками оружейных систем.
На выходе формируется структурированный JSON с аналитической оценкой каждого образца.

## Модель анализирует технические параметры, историю эксплуатации и характеристики системы и классифицирует:

1) регион применения
2) роль системы (offensive / defensive / deterrence / support)
3) уровень угрозы (low / medium / high)
4) технологический уровень (low / medium / advanced)
5) рыночную ценность (low / medium / high)
6) краткий AI-вывод (краткий аналитический вывод)

### Используемые технологии
- Python 3.10+
- pandas
- OpenAI-compatible API (Xiaomi Mimo API)
- JSON


## Перед запуском проекта необходимо:

1) Установка зависимостей (Втавить в консоль):
`pip install pandas openai`
2) Втавить ключ API в .env
`MIMO_API_KEY = ваш ключ`

Сгенерировать ключ можно на сайте: https://platform.xiaomimimo.com/docs/en-US/welcome

### А вставив мой код приглашения `H4QUUD` вы получите 2$ бонусом
## Запуск проекта

```cmd
python main.py
```
    
## Входные данные (CSV)
Ссылка на датасет: https://www.kaggle.com/datasets/maulikgajera/global-military-arsenal-dataset-weapons-systems

Файл `Global Weapons Systems.csv` содержит следующие поля:

***Пример:***
| Weapon_Name  | Country_of_Origin | Manufacturer | Category | Subcategory | Caliber | Unit_Cost_USD |
| ------------ | ----------------- | ------------ | --------------- | ----------------- | ------------- | ------------- |
| M4A1 Carbine | USA               | Colt/FN Herstal | Small Arm | Assault Rifle| 5.56x45mm NATO | 1200    |

А также еще 29 полей для классификации

## Выходные данные (JSON)

Результат сохраняется в `Analysis.json`.

### Пример:
```python
[
  {
    "Weapon_Name": "M4A1 Carbine",
    "analysis": {
      "region": "europe",
      "role": "offensive",
      "threat_level": "medium",
      "tech_level": "medium",
      "market_value": "high",
      "ai_comment": "M4A1 - основная штурмовая винтовка НАТО, широко экспортируемая и боепроверенная, представляет собой надежное и массовое стрелковое вооружение с высокой рыночной стоимостью."
    }
  }
]
```
В выходном файле `Analysis.json` проанализированно всего 100 / 10000 едениц военного вооружения для экономии токенов и денег. 

### Для увеличения ответов в выходной файл необходимо убрать/поменять данный костыль:
```python
    if i == 99:
            break
```