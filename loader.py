def load_schedule(data: dict) -> str:
    has_old = "startsAt" in data and data["startsAt"] is not None
    has_new = "startAt" in data and data["startAt"] is not None

    if not has_old and not has_new:
        raise KeyError(
            "Отсутствует время начала: не найдены поля startsAt или startAt"
        )

    if has_old and has_new:
        if data["startsAt"] != data["startAt"]:
            raise ValueError(
                f"Конфликт полей: startsAt ({data['startsAt']}) != startAt"
                f" ({data['startAt']})"
            )
        return str(data["startAt"])

    return str(data["startAt"] if has_new else data["startsAt"])
