class RouteData:
    BASE_URL = "https://ez-route.stand.praktikum-services.ru/"
    ADDRESS_FROM = "Хамовнический вал, 34"
    ADDRESS_TO = "Зубовский бульвар, 37"
    SAME_ADDRESS = "Хамовнический вал, 34"


class TaxiTariffs:
    WORK = "Рабочий"
    SLEEPY = "Сонный"
    VACATION = "Отпускной"
    TALKATIVE = "Разговорчивый"
    COMFORTING = "Утешительный"
    GLOSSY = "Глянцевый"

    DESCRIPTIONS = {
        WORK: "Для деловых особ, которых отвлекают",
        SLEEPY: "Для тех, кто не выспался",
        VACATION: "Если пришла пора отдохнуть",
        TALKATIVE: "Если мысли не выходят из головы",
        COMFORTING: "Если хочется свернуться калачиком",
        GLOSSY: "Если нужно блистать",
    }
