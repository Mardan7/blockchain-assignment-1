# PROMPTS.md

Во время работы над Blockchain Assignment я задавал вопросы ChatGPT, чтобы лучше понять темы, исправить ошибки и разобраться, как работают разные части проекта.

## Task 1 — SHA-256

1. Объяснить простыми словами, что такое SHA-256 и как он работает.
2. Объяснить, зачем нужен padding и почему сообщение должно быть длиной в 512 бит.
3. Почему для сообщения из 56 символов после padding получается 128 байт?
4. Объяснить, как сообщение делится на блоки по 512 бит.
5. Объяснить, что такое ROTR, XOR, Ch, Maj и зачем они нужны.
6. Объяснить, как работает message schedule и откуда берутся 64 слова.
7. Помочь понять, как работают основные раунды SHA-256.
8. Объяснить, как проверить результат SHA-256 через hashlib.

## Task 2 — Merkle Tree

1. Объяснить простыми словами, что такое Merkle Tree.
2. Как правильно построить Merkle Root из списка записей?
3. Что делать, если количество хешей нечётное?
4. Объяснить, как работает merkle_proof и зачем нужен sibling hash.
5. Как проверить запись через verify_proof без полного дерева?

## Task 3 — Blockchain

1. Объяснить, что такое блокчейн и из чего состоит один блок.
2. Для чего нужны previous_hash и merkle_root?
3. Как правильно собрать header блока?
4. Почему изменение одного поля меняет hash блока?
5. Как сохранять блоки и ожидающие записи в JSON-файл?
6. Как сделать так, чтобы два окна программы использовали один chain.json?
7. Почему нужно каждый раз заново загружать данные из файла?

## Task 4 — Mining

1. Объяснить, что такое Mining и Proof of Work.
2. Для чего нужен nonce?
3. Как проверять, что hash начинается с двух нулей?
4. Почему nonce нужно увеличивать, пока не найдётся подходящий hash?
5. Как добавить reward майнеру перед созданием блока?

## Task 5 — Verification

1. Объяснить, как проверить правильность всей цепочки блоков.
2. Как проверить number каждого блока?
3. Как проверить previous_hash?
4. Как заново посчитать Merkle Root?
5. Как проверить block hash и Proof of Work?
6. Почему при изменении старой записи Verify должен показать номер сломанного блока?

## Task 6 — Console Client

1. Как получить имя майнера через sys.argv[1]?
2. Как проверить, что пользователь запустил программу без имени майнера?
3. Как сделать простое меню через while и if/elif?
4. Как подключить функции из blockchain.py и merkle.py?
5. Как показывать ожидающие записи?
6. Как показывать список блоков и детали выбранного блока?
7. Как обработать неправильный ввод, чтобы программа не закрывалась?
8. Как сделать Merkle proof через меню?
9. Как сделать так, чтобы два окна сразу видели изменения одного файла?

## Testing and Debugging

1. Как проверить SHA-256 на разных входных данных?
2. Как проверить Merkle Root для 1, 2, 3 и нечётного количества записей?
3. Почему появляется ошибка NameError: H_INIT is not defined?
4. Как проверить, что изменение записи ломает Merkle Root?
5. Как тестировать blockchain через временный JSON-файл?
6. Почему тест Proof of Work должен использовать правильно пересчитанный hash без двух нулей?
7. Как исправить ошибки в тестах и проверить все функции проекта?

## Final Report

1. Какие скриншоты нужны для демонстрации двух майнеров?
2. Как показать, что второй майнер видит новый блок?
3. Как показать успешный Merkle proof?
4. Как показать, что Verify находит изменённую запись?
5. Что нужно написать в README.md и как описать ограничения проекта?

---

ChatGPT использовался для объяснения тем, помощи с пониманием заданий и поиска ошибок во время разработки.
## Assignment 2 — Codex (2026-12-28)

- Request: review the provided Assignment 2 requirements and continue in the existing Assignment 1 repository.
- Repository inspected: `Mardan7/blockchain-assignment-1`; work started on branch `assignment-2`, based on the completed `assignment-1` commit.
- The user supplied the detailed seven-task Assignment 2 implementation request in this chat. Codex generated or modified the Assignment 2 task modules, tests, README updates, and report skeleton; exact task commit hashes are recorded in `report/draft-2.md`.
- The implementation imports the Assignment 1 SHA-256 and Merkle modules, which remain unchanged, and stores Assignment 2 chain data separately.
