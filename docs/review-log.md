# Журнал code review

## Перевірені pull request

### PR 1 — пагінація

- Посилання: https://github.com/LyahovchukSergiy/engineering-culture-2026-template/pull/3
- Ключова знахідка: зріз `items[offset:limit]` неправильно обчислює кінець сторінки, а перевірка `total >= 0` не підтверджує правильність пагінації; також зміна відповіді `GET /items` на `ItemPage` змінює публічний контракт API.

### PR 2 — часткове оновлення

- Посилання: https://github.com/LyahovchukSergiy/engineering-culture-2026-template/pull/4
- Ключова знахідка: використання `ItemCreate` для PATCH не підтримує справжнє часткове оновлення, а для відсутнього `item_id` потрібно повертати 404, не створюючи запис.

## Відгуки на власний PR

- PR #15: https://github.com/EduardST-coder/lost-and-found-system/pull/15
- Власних review-коментарів не отримано; PR злито в `main` через Squash and merge.
