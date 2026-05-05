import os
import json
import pandas as pd
from openai import OpenAI


INPUT_CSV = "Global Weapons Systems.csv"


OUTPUT_JSON = "Analysis.json"


client = OpenAI(
    api_key=os.getenv("MIMO_API_KEY"),
    base_url="https://api.xiaomimimo.com/v1"
)

SYSTEM_PROMPT = """
Ты самый гениальный военный аналитик, на тебя надеется всё человечество
Проанализируй входящий csv-файл и верни СТРОГО JSON

Формат:
{
    "region": "europe|asia-pacific|middle-east|africa|americas",
    "role": "offensive|defensive|deterrence|support",
    "threat_level": "low|medium|high",
    "tech_level": "low|medium|advanced",
    "market_value": "low|medium|high",
    "ai_comment": "краткий аналитический вывод (1-2 предложения)"
}

Правила:
- Учитывай все передаваемые параметры для правильного ответа по формату
- ai_comment должен быть кратким и по делу

ВСЕ данные в ОДНОМ JSON!

"""


def create_user_prompt(row):
    return f"""
Weapon: {row.Weapon_Name}
Country: {row.Country_of_Origin}
Manufacturer: {row.Manufacturer}

Category: {row.Category}
Subcategory: {row.Subcategory}

Year Introduced: {row.Year_Introduced}
Year Retired: {row.Year_Retired}
Status: {row.Service_Status}

Caliber: {row.Caliber}
Action_type: {row.Action_Type}
Effective Range: {row.Effective_Range_m}
Max Range: {row.Max_Range_m}
Speed: {row.Max_Speed_kmh}
Weight: {row.Weight_kg}
Lenght: {row.Length_mm}

Cost: {row.Unit_Cost_USD}
Operators: {row.Num_Operator_Nations}

NATO Compatible: {row.NATO_Compatible}
Export Status: {row.Export_Status}
Combat Proven: {row.Combat_Proven}
Theater_of_Operation: {row.Theater_of_Operation}

Operating_Environment: {row.Operating_Environment}
Guidance: {row.Guidance_System}
Propulsion: {row.Propulsion_Type}
Protection: {row.Protection_Level}

Notes: {row.Notes}
"""


def LLM_analysis(prompt):

    try:
        completion = client.chat.completions.create(
            model="mimo-v2.5-pro",
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role":"user",
                    "content": prompt
                }
                ],
            max_completion_tokens=1024,
            temperature=0.8,
            response_format={"type": "json_object"}
        )

        return json.loads(completion.choices[0].message.content)
    
    except Exception as e:
        print("ERROR",e)
        return None

def main():

    df = pd.read_csv(INPUT_CSV)

    results = []
    
    for i, row in df.iterrows():
        prompt = create_user_prompt(row)

        analysis = LLM_analysis(prompt)
        print(analysis)
        
        results.append({
            "Weapon_Name": row.Weapon_Name,
            "analysis": analysis
        })
        print(f"Обработано строк - {i+1}")
        if i == 99:
            break

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"ВЫПОЛНЕНО, РЕЗУЛТАТ В ФАЙЛЕ {OUTPUT_JSON}")

if __name__ == "__main__":
    main()