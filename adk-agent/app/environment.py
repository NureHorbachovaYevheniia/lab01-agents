# ruff: noqa: RUF001
"""Перевірені відомості про архітектурні стилі.
Джерела: Microsoft Azure Architecture Center (layered, microservices, event-driven):
https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/
IBM, Client/server architecture:
https://www.ibm.com/docs/en/itcam-app-mgr/7.2.1?topic=c-clientserver-architecture
Microsoft, Pipes and Filters:
https://learn.microsoft.com/en-us/azure/architecture/patterns/pipes-and-filters
A. Cockburn, Hexagonal Architecture (2005):
https://alistaircockburn.us/hexagonal-architecture/
"""

STYLES: dict[str, str] = {
    "layered": "Шарувата архітектура: компоненти згруповані за відповідальністю у шари, наприклад представлення, бізнес-логіка та доступ до даних. Шари взаємодіють через визначені інтерфейси.",
    "client-server": "Клієнт-серверна архітектура: клієнт запитує дані або послуги, а сервер їх надає. Клієнт і сервер мають різні ролі.",
    "microservices": "Мікросервісна архітектура: застосунок складається з автономних сервісів, які можна розгортати незалежно. Сервіси взаємодіють через визначені інтерфейси.",
    "event-driven": "Подієво-орієнтована архітектура: виробники публікують події, а споживачі реагують на них. Виробник не повинен знати конкретних споживачів події.",
    "pipes-and-filters": "Конвеєр і фільтри: обробка даних розбивається на окремі фільтри, які передають результат наступним етапам через канали. Фільтри можна повторно використовувати.",
    "hexagonal": "Гексагональна архітектура (порти й адаптери): ядро застосунку відокремлюється від зовнішніх технологій через порти. Адаптери реалізують взаємодію з інтерфейсом, базою даних або іншими системами.",
}
NOT_FOUND = "NOT_FOUND"


def normalize_name(name: str) -> str:
    """Normalize an English style identifier."""
    return "-".join(name.strip().lower().replace("_", " ").split())


def lookup_architecture_style(name: str) -> str:
    """Return verified facts about one architecture style.

    Args:
        name: One identifier: layered, client-server, microservices,
            event-driven, pipes-and-filters, hexagonal.
    Returns:
        Verified description, or a string beginning with NOT_FOUND.
    """
    key = normalize_name(name)
    if key not in STYLES:
        return f"{NOT_FOUND}: no verified information about {name!r}."
    return f"{key}: {STYLES[key]}"
