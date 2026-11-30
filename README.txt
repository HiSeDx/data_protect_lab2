В основі лаби – основні прийоми криптографії: зсув і заміна. Працює тільки з великими англійськими
буквами.

Як шифрується:
1. Зсув Цезаря, але кожна наступна буква зсувається на 1 більше.
   Наприклад зсув 4 і AAA -> A+4, A+5, A+6 = EFG.
2. Результат проганяю через rotor[0], потім rotor[1], потім rotor[2].
   Ротор працює так: A -> перша буква ротора, B -> друга і т.д.

Розшифрування - все навпаки: спочатку ротори з кінця (2, 1, 0), де
шукаю букву в роторі і беру букву алфавіту на тому ж місці, а потім
зсув назад (віднімаю shift + i).

В коді
- caesar_shift / caesar_unshift - зсув вперед і назад, % 26 щоб після Z
  знову йшло A.
- rotor_forward / rotor_backward - заміна через ротор і зворотня заміна.
- encode / decode - збирають все докупи в правильному порядку.
- внизу читаю ввід як у CodinGame і виводжу результат.


python enigma.py
і ввести по рядку:
  ENCODE (або DECODE)
  зсув
  rotor[0]
  rotor[1]
  rotor[2]
  повідомлення
тест 1:
  ENCODE
  4
  BDFHJLCPRTXVZNYEIWGAKMUSQO
  AJDKSIRUXBLHWTMCQGZNPYFVOE
  EKMFLGDQVZNTOWYHXUSPAIBRCJ
  AAA
Виводить: KQF

тест 3:
  DECODE
  9
  BDFHJLCPRTXVZNYEIWGAKMUSQO
  AJDKSIRUXBLHWTMCQGZNPYFVOE
  EKMFLGDQVZNTOWYHXUSPAIBRCJ
  PQSACVVTOISXFXCIAMQEM
Виводить: EVERYONEISWELCOMEHERE

Обидва приклади співпадають з тим, що в завданні.
