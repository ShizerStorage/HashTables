import math

# Вхідні дані
SEQUENCE = "Хто грошима величається, той без душі зостачається."
WORDS = [w.strip(".,").upper() for w in SEQUENCE.split()]

# Позиції букв українського алфавіту
UA_ALPHABET = {
    'А': 1, 'Б': 2, 'В': 3, 'Г': 4, 'Ґ': 5, 'Д': 6, 'Е': 7, 'Є': 8, 'Ж': 9, 'З': 10,
    'И': 11, 'І': 12, 'Ї': 13, 'Й': 14, 'К': 15, 'Л': 16, 'М': 17, 'Н': 18, 'О': 19,
    'П': 20, 'Р': 21, 'С': 22, 'Т': 23, 'У': 24, 'Ф': 25, 'Х': 26, 'Ц': 27, 'Ч': 28,
    'Ш': 29, 'Щ': 30, 'Ь': 31, 'Ю': 32, 'Я': 33
}

def get_key_value(word):
    """Обчислення суми кодів літер слова"""
    return sum(UA_ALPHABET.get(char, 0) for char in word)

# Хеш-функції
def hash_division(key, m=13):
    return key % m

def hash_multiplication(key, m=16):
    A = (math.sqrt(5) - 1) / 2  # ~0.618
    return math.floor(m * ((key * A) % 1))

def build_chained_table(words, method='div'):
    if method == 'div':
        m = 13
        h_func = hash_division
    else:
        m = 16
        h_func = hash_multiplication
        
    table = [[] for _ in range(m)]
    
    for word in words:
        key_val = get_key_value(word)
        idx = h_func(key_val, m)
        table[idx].append(word)
        
    return table, m

def display_chained_table(table, title):
    print(f"\n--- {title} ---")
    for i, chain in enumerate(table):
        if chain:
            print(f"Індекс {i:02d}: {chain} (K={i})")
        else:
            print(f"Індекс {i:02d}: []")

def build_open_addressing_table(words, method='div'):
    if method == 'div':
        m = 13
        h_func = hash_division
    else:
        m = 16
        h_func = hash_multiplication

    table = [None] * m
    
    for word in words:
        key_val = get_key_value(word)
        start_idx = h_func(key_val, m)
        
        inserted = False
        for i in range(m):
            curr_idx = (start_idx + i) % m
            if table[curr_idx] is None:
                table[curr_idx] = word
                inserted = True
                break
        
        if not inserted:
            print(f"Помилка: Таблиця переповнена для слова {word}")

    return table

# Виконання
table_div, _ = build_chained_table(WORDS, 'div')
display_chained_table(table_div, "Відкрита хеш-таблиця (Метод ділення, M=13)")

table_mult, _ = build_chained_table(WORDS, 'mult')
display_chained_table(table_mult, "Відкрита хеш-таблиця (Метод множення, M=16)")

def display_oa_table(table, title):
    print(f"\n--- {title} ---")
    print("Індекс | Слово")
    print("-------|-------")
    for i, item in enumerate(table):
        val = item if item else "(NULL)"
        print(f"{i:02d}     | {val}")

# Виконання
oa_table_div = build_open_addressing_table(WORDS, 'div')
display_oa_table(oa_table_div, "Закрита хеш-таблиця (Ділення, M=13)")

oa_table_mult = build_open_addressing_table(WORDS, 'mult')
display_oa_table(oa_table_mult, "Закрита хеш-таблиця (Множення, M=16)")