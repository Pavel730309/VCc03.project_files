import os, json, argparse
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from typing import Dict, Any, List, Optional

# Optional LLM adaptor (CrewAI picks env OPENAI_API_KEY/BASE)
os.environ.setdefault("OPENAI_MODEL", os.getenv("OPENAI_MODEL", "gpt-5-nano"))
load_dotenv()

from tools.web_fetch import fetch_url_text

def tool_web_fetch(url: str) -> str:
    try:
        return fetch_url_text(url)
    except Exception as e:
        return f"[web_fetch error] {e}"

def make_agents() -> Dict[str, Agent]:
    # Simple tool registry
    from crewai_tools import ScrapeWebsiteTool
    
    web_tool = ScrapeWebsiteTool()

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
        tools=[web_tool],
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

def run_crew(user_query: str) -> str:
    agents = make_agents()
    tasks = make_tasks(agents, user_query)
    crew = Crew(
        agents=list(agents.values()),
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )
    result = crew.kickoff()
    return str(result)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", default="сканер штрих-кодов C70 2D купить")
    args = parser.parse_args()
    print("=== CREW START ===")
    final = run_crew(args.query)
    print("\n=== FINAL REPORT ===")
    print(final)
