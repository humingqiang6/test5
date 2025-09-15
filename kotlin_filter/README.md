# Функция фильтрации строк Kotlin

Этот файл содержит функцию `filterStrings`, которая фильтрует список строк на основе заданного предиката.

## Описание функции

```kotlin
fun filterStrings(strings: List<String>, predicate: (String) -> Boolean): List<String>
```

Функция принимает два параметра:
- `strings`: Список строк для фильтрации
- `predicate`: Лямбда-выражение, определяющее условие фильтрации

Функция возвращает новый список, содержащий только те строки, которые удовлетворяют условию предиката.

## Пример использования

В примере демонстрируется фильтрация списка слов, где выбираются только слова, начинающиеся с буквы "a":

```kotlin
val words = listOf("apple", "banana", "avocado", "cherry", "apricot")
val filteredWords = filterStrings(words) { it.startsWith("a") }
```

Результат выполнения:
- Исходный список: [apple, banana, avocado, cherry, apricot]
- Отфильтрованный список: [apple, avocado, apricot]