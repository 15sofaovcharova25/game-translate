import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

# Приветствие и имя пользователя
print("="*40)
print("🎮 ДОБРО ПОЖАЛОВАТЬ В ЯЗЫКОВУЮ ИГРУ!")
print("="*40)
name = input("Как тебя зовут? ")
print(f"\nПривет, {name}! 👋")
print("Давай проверим твои знания языков!")
print("="*40)

# Категории слов
categories = {
    "animals": ["кот", "собака", "слон", "лев", "тигр", "жираф", "зебра", "обезьяна", "медведь", "волк", "лиса", "заяц", "ёжик", "белка"],
    "food": ["яблоко", "банан", "пицца", "суп", "хлеб", "молоко", "сыр", "мясо", "рыба", "торт", "шоколад", "мороженое", "салат", "кофе"],
    "home": ["стол", "стул", "кровать", "окно", "дверь", "лампа", "телевизор", "холодильник", "диван", "зеркало", "шкаф", "ковёр", "полка"],
    "nature": ["солнце", "луна", "звезда", "дождь", "снег", "ветер", "гора", "река", "море", "лес", "поле", "озеро", "небо", "цветок"],
    "verbs": ["бежать", "прыгать", "петь", "танцевать", "рисовать", "читать", "писать", "говорить", "слушать", "смотреть", "думать", "любить"],
    "adverbs": ["быстро", "медленно", "громко", "тихо", "хорошо", "плохо", "красиво", "вкусно", "весело", "грустно", "легко", "трудно"],
    "clothes": ["рубашка", "брюки", "платье", "шапка", "куртка", "пальто", "обувь", "шапка", "шарф", "перчатки"],
    "professions": ["учитель", "врач", "инженер", "программист", "художник", "музыкант", "повар", "водитель", "строитель", "журналист"],
    "idioms": ["бить баклуши", "сесть в лужу", "кот наплакал", "делать из мухи слона", "зарубить на носу", "язык проглотил", "золотые руки", "водить за нос"]
}

# Выбор категории
print(f"\n📚 {name}, выбери категорию:")
for cat in categories.keys():
    print(f"  - {cat}")
category = input("\nТвой выбор: ")

# Выбор языка
print("\n🌍 Языки: en - английский, it - итальянский, fr - французский, es - испанский, de - немецкий")
lang = input(f"{name}, какой язык учим? ")

# Игровые переменные
score = 0
errors = 0
max_errors = 5
used_words = []

print("\n" + "="*40)
print(f"🎮 {name}, ИГРА НАЧИНАЕТСЯ!")
print(f"📂 Категория: {category}")
print(f"🌎 Язык: {lang}")
print(f"❌ Можно ошибиться: {max_errors} раз")
print("="*40)

while errors < max_errors:
    # Выбираем новое слово
    available_words = [w for w in categories[category] if w not in used_words]
    if not available_words:
        print(f"\n🎉 {name}, ТЫ ВЫУЧИЛ ВСЕ СЛОВА В ЭТОЙ КАТЕГОРИИ!")
        break
        
    word = random.choice(available_words)
    used_words.append(word)
    
    print(f"\n📝 Слово {len(used_words)}/{len(categories[category])}: {word}")
    print(f"📊 Счёт: {score} | ❌ Ошибки: {errors}/{max_errors}")
    
    input(f"{name}, нажми Enter и говори перевод...")
    
    # Запись
    recording = sd.rec(int(3 * 44100), samplerate=44100, channels=1, dtype="int16")
    sd.wait()
    wav.write("temp.wav", 44100, recording)
    
    # Распознавание
    recognizer = sr.Recognizer()
    with sr.AudioFile("temp.wav") as source:
        audio = recognizer.record(source)
    
    try:
        text = recognizer.recognize_google(audio, language="ru-RU").lower()
        print(f"💬 Ты сказал: {text}")
        
        # Перевод
        translator = Translator()
        correct = translator.translate(word, dest=lang).text.lower()
        print(f"✅ Правильно: {correct}")
        
        # Проверка
        if text == correct:
            print(f"🎉 {name}, ПРАВИЛЬНО! +1 очко")
            score += 1
        else:
            print(f"❌ {name}, НЕПРАВИЛЬНО!")
            errors += 1
            
    except:
        print("❌ Ошибка распознавания")
        errors += 1

# Итоги
print("\n" + "="*40)
print(f"🏁 {name}, ИГРА ОКОНЧЕНА!")
print("="*40)
print(f"📂 Категория: {category}")
print(f"📊 Правильных ответов: {score}")
print(f"❌ Ошибок: {errors}/{max_errors}")
print(f"📚 Изучено слов: {len(used_words)}/{len(categories[category])}")

# Оценка
if errors == 0:
    print(f"🏆 {name}, ТЫ БЕЗУПРЕЧЕН! Идеальный результат!")
elif score/len(used_words) >= 0.8:
    print(f"🌟 {name}, ОТЛИЧНЫЙ РЕЗУЛЬТАТ! Ты хорошо знаешь эти слова!")
elif score/len(used_words) >= 0.6:
    print(f"👍 {name}, ХОРОШО! Но есть куда расти!")
else:
    print(f"💪 {name}, НИЧЕГО СТРАШНОГО! Попробуй ещё раз!")
print("="*40)
