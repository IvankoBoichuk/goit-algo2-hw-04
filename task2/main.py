from trie import Trie


class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        """
        Підраховує кількість слів, що закінчуються заданим шаблоном (суфіксом).

        Args:
            pattern: Суфікс для пошуку (рядок)

        Returns:
            int: Кількість слів з заданим суфіксом

        Raises:
            TypeError: Якщо pattern не є рядком або порожній
        """
        # Перевірка вхідних даних
        if not isinstance(pattern, str):
            raise TypeError(
                f"Illegal argument for count_words_with_suffix: pattern = {pattern} must be a string"
            )

        if not pattern:
            raise TypeError(
                f"Illegal argument for count_words_with_suffix: pattern must be a non-empty string"
            )

        # Отримуємо всі слова з дерева
        all_words = self.keys()

        # Підраховуємо слова, що закінчуються на заданий pattern
        count = 0
        for word in all_words:
            if word.endswith(pattern):
                count += 1

        return count

    def has_prefix(self, prefix) -> bool:
        """
        Перевіряє наявність слів із заданим префіксом.

        Args:
            prefix: Префікс для пошуку (рядок)

        Returns:
            bool: True, якщо існує хоча б одне слово з заданим префіксом, інакше False

        Raises:
            TypeError: Якщо prefix не є рядком
        """
        # Перевірка вхідних даних
        if not isinstance(prefix, str):
            raise TypeError(
                f"Illegal argument for has_prefix: prefix = {prefix} must be a string"
            )

        # Порожній префікс - завжди True, якщо дерево не порожнє
        if not prefix:
            return not self.is_empty()

        # Проходимо по дереву згідно з префіксом
        current = self.root
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]

        # Якщо дійшли сюди, префікс існує
        # Перевіряємо, чи є хоча б одне слово, що починається з цього префікса
        # Це можна зробити, перевіривши чи поточний вузол є кінцем слова
        # або чи є у нього нащадки
        return current.value is not None or len(current.children) > 0


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Перевірка наявності префікса
    assert trie.has_prefix("app") == True  # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True  # banana
    assert trie.has_prefix("ca") == True  # cat
