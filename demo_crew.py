import os, json, argparse
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from typing import Dict, Any, List, Optional

# Демонстрационная версия без реального API
load_dotenv()

from tools.web_fetch import fetch_url_text

def tool_web_fetch(url: str) -> str:
    try:
        return fetch_url_text(url)
    except Exception as e:
        return f"[web_fetch error] {e}"

def make_agents() -> Dict[str, Agent]:
    # Демонстрационные агенты без реального LLM
    pm = Agent(
        role="Project Manager",
        goal="Декомпозировать цель, собирать результаты, выпускать финальный отчёт.",
        backstory="Опытный PM SEO‑проектов.",
        verbose=True,
    )
    scraper = Agent(
        role="Web Scraper", 
        goal="Доставать текст страниц конкурентов/серпа по URL.",
        backstory="Техник по парсингу HTML.",
        verbose=True,
        allow_delegation=False,
    )
    seo = Agent(
        role="SEO Analyst",
        goal="Извлекать ключевые фразы, интенты, группировать.",
        backstory="SEO‑аналитик.",
        verbose=True,
    )
    planner = Agent(
        role="Content Planner",
        goal="Собрать структуру лендинга и бриф на тексты.",
        backstory="Контент‑стратег.",
        verbose=True,
    )
    return {"pm": pm, "scraper": scraper, "seo": seo, "planner": planner}

def make_tasks(agents: Dict[str, Agent], user_query: str) -> List[Task]:
    t1 = Task(
        description=(
            "Исследуй SERP по теме «сканер штрих‑кодов 2D C70 / купить / обзор / сравнение». "
            "Подготовь 10–15 URL конкурентов и тезисные заметки об их УТП. "
            f"Учитывай пользовательский запрос: {user_query!r}."
        ),
        expected_output="JSON: [{'url': ..., 'notes': 'УТП/характеристики/цена'}]",
        agent=agents["pm"],
    )
    t2 = Task(
        description=(
            "Извлеки ключевые фразы и интенты (информационный/коммерческий/навигационный) "
            "из материалов задания t1 и известных тебе SEO‑паттернов. "
            "Сгруппируй по похожести (черновик)."
        ),
        expected_output="JSON: {'keywords': [{'phrase': ..., 'intent': ...}], 'groups': {...}}",
        agent=agents["seo"],
    )
    t3 = Task(
        description=(
            "Уточни кластера для лендинга C70: секции H1‑H3, главные и поддерживающие запросы."
        ),
        expected_output="JSON: {'clusters': {'H1/Section': ['kw1','kw2',...]}}",
        agent=agents["seo"],
    )
    t4 = Task(
        description=(
            "На базе кластеров сформируй структуру лендинга: блоки, заголовки, тезисы, FAQ, CTA. "
            "Добавь мини‑бриф для копирайтера."
        ),
        expected_output="Markdown: outline + brief.",
        agent=agents["planner"],
    )
    t5 = Task(
        description=(
            "Собери краткое executive summary и единый отчёт для заказчика (итог по t1‑t4)."
        ),
        expected_output="Markdown с итогами + JSON приложения при необходимости.",
        agent=agents["pm"],
    )
    return [t1, t2, t3, t4, t5]

def demo_run_crew(user_query: str) -> str:
    print("=== ДЕМОНСТРАЦИЯ CREWAI СИСТЕМЫ ===")
    print(f"Запрос: {user_query}")
    print()
    
    agents = make_agents()
    tasks = make_tasks(agents, user_query)
    
    print("=== АГЕНТЫ СОЗДАНЫ ===")
    for name, agent in agents.items():
        print(f"- {name}: {agent.role}")
    print()
    
    print("=== ЗАДАЧИ СОЗДАНЫ ===")
    for i, task in enumerate(tasks, 1):
        desc = task.description[:100].replace('\u2011', '-')
        print(f"{i}. {desc}...")
    print()
    
    # Демонстрационные результаты
    demo_results = {
        "competitors": [
            {"url": "https://example1.com", "notes": "Сканер C70 - профессиональное решение для розничной торговли"},
            {"url": "https://example2.com", "notes": "2D сканер C70 - высокая скорость сканирования"},
            {"url": "https://example3.com", "notes": "C70 купить - лучшая цена на рынке"}
        ],
        "keywords": [
            {"phrase": "сканер штрих-кодов C70", "intent": "коммерческий"},
            {"phrase": "2D сканер C70 купить", "intent": "коммерческий"},
            {"phrase": "C70 характеристики", "intent": "информационный"},
            {"phrase": "сканер C70 цена", "intent": "коммерческий"}
        ],
        "clusters": {
            "H1 - Главная": ["сканер штрих-кодов C70", "2D сканер C70"],
            "H2 - Характеристики": ["C70 технические характеристики", "скорость сканирования C70"],
            "H2 - Цена": ["C70 купить", "цена сканера C70", "C70 стоимость"]
        },
        "landing_structure": {
            "hero": "Профессиональный 2D сканер C70 для бизнеса",
            "features": ["Высокая скорость", "Надежность", "Простота использования"],
            "pricing": "Конкурентные цены на C70",
            "faq": ["Как работает C70?", "Где купить C70?", "Гарантия на C70?"]
        }
    }
    
    print("=== ДЕМОНСТРАЦИОННЫЕ РЕЗУЛЬТАТЫ ===")
    print("1. Исследование конкурентов:")
    for comp in demo_results["competitors"]:
        print(f"   - {comp['url']}: {comp['notes']}")
    print()
    
    print("2. Ключевые слова:")
    for kw in demo_results["keywords"]:
        print(f"   - {kw['phrase']} ({kw['intent']})")
    print()
    
    print("3. Кластеризация:")
    for section, keywords in demo_results["clusters"].items():
        print(f"   {section}: {', '.join(keywords)}")
    print()
    
    print("4. Структура лендинга:")
    for section, content in demo_results["landing_structure"].items():
        print(f"   {section}: {content}")
    print()
    
    return json.dumps(demo_results, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", default="сканер штрих-кодов C70 2D купить")
    args = parser.parse_args()
    print("=== CREW START ===")
    final = demo_run_crew(args.query)
    print("\n=== FINAL REPORT ===")
    print(final)
