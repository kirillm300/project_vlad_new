
QUESTS = {
    "quest_01": {
        "title": "🌲 Шепчущий лес",
        "steps": [
            {
                "text": "Ты входишь в Шепчущий лес. Между деревьями висит рваная паутина. На ветке — мальчишка лет десяти, ноги в липких нитях. Внизу, в тумане, что-то медленно дышит.\n\n«Не подходи… оно ждёт, когда ты подойдёшь», — шепчет он.",
                "choices": [
                    {
                        "text": "🏹 Срезать паутину стрелой",
                        "check": {"stat": "agility", "dc": 12},
                        "success": "Ты метко пускаешь стрелу — паутина рвётся, мальчишка падает в твои руки!",
                        "fail": "Стрела пролетает мимо — из тумана выпрыгивает огромный паук!",
                        "next_step": 1
                    },
                    {
                        "text": "⚔️ Войти в туман с оружием",
                        "check": {"stat": "strength", "dc": 14},
                        "success": "Ты рубишь паутика одним ударом — мальчишка спасён!",
                        "fail": "Паук оказывается сильнее — ты ранен, но отступаешь!",
                        "next_step": 1
                    },
                    {
                        "text": "🚪 Уйти — не моя проблема",
                        "next_step": 2,
                        "flags": {"mercy": -1}
                    }
                ]
            },
            {
                "text": "Мальчишка благодарит тебя и дарит странный камень.\n\n🎁 Получен: Осколок Звезды\n💰 +50 золота",
                "choices": [
                    {
                        "text": "▶️ Продолжить",
                        "next_step": 3
                    }
                ],
                "rewards": {"gold": 50, "item": "Осколок Звезды"}
            },
            {
                "text": "Ты уходишь, оставив мальчишку. Твоё сердце тяжелее.\n\n💔 -1 Милосердие",
                "choices": [
                    {
                        "text": "▶️ Продолжить",
                        "next_step": 3
                    }
                ],
                "flags": {"mercy": -1}
            },
            {
                "text": "🏆 Квест завершён!\n\nТы возвращаешься в лагерь с новыми силами.\n\n✨ +100 опыта",
                "choices": [
                    {
                        "text": "🏕️ В лагерь",
                        "next_step": "end"
                    }
                ],
                "rewards": {"exp": 100}
            }
        ]
    }
}

ENEMIES = {
    "wolf": {
        "name": "🐺 Волк-тенегрыз",
        "hp": 60,
        "damage": 10,
        "exp": 50,
        "gold": 30
    },
    "spider": {
        "name": "🕷️ Гигантский паук",
        "hp": 80,
        "damage": 15,
        "exp": 80,
        "gold": 50
    }
}

CLASSES = {
    "warrior": {
        "name": "🗡️ Клинок",
        "stats": {"strength": 8, "agility": 5, "intelligence": 4, "charisma": 5, "endurance": 8},
        "hp": 120,
        "mana": 30
    },
    "ranger": {
        "name": "🏹 Следопыт",
        "stats": {"strength": 5, "agility": 8, "intelligence": 5, "charisma": 6, "endurance": 6},
        "hp": 100,
        "mana": 50
    },
    "mage": {
        "name": "🔮 Рунный маг",
        "stats": {"strength": 4, "agility": 5, "intelligence": 9, "charisma": 6, "endurance": 6},
        "hp": 80,
        "mana": 100
    },
    "rogue": {
        "name": "🎭 Плут",
        "stats": {"strength": 5, "agility": 7, "intelligence": 6, "charisma": 9, "endurance": 5},
        "hp": 90,
        "mana": 60
    }
}

