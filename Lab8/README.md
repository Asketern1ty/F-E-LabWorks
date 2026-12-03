# Лабораторна робота №8 — варіант 27

Номер у загальному списку: 87. Кількість варіантів: 30. `(87 - 1) % 30 + 1 = 27`.
Макет: сторінка 73 методичних вказівок. Сайт інженерної компанії.

## Запуск
1. Розпакувати архів.
2. Відкрити index.html у браузері (або через VS Code Live Server).
3. Змінити ПІБ і групу у тегу `<title>` файла index.html.

HTML5 та CSS3 реалізують розмітку й адаптивне оформлення. JavaScript використано лише для перемикання слайдів/галереї та демонстрації перевірки форми. Дані форми не відправляються на сервер. Фотографії підключено з Pexels; автори й джерела наведені у PHOTO_CREDITS.md. Піктограми — окремі векторні SVG-файли. Збережено структуру й кольорову гаму макета. Контакти демонстраційні.

## Фотографії
За замовчуванням фотографії завантажуються з Pexels через інтернет. Щоб зберегти їх локально, за наявності Python 3 запустити `python download_photos.py` (на Windows також можна `py download_photos.py`). Скрипт завантажить JPEG у images та змінить посилання у HTML/CSS на локальні лише після успішного завантаження всіх шести файлів. Якщо завантаження не вдалося, відкрийте сторінки з PHOTO_CREDITS.md і збережіть фото вручну під зазначеними іменами, потім замініть URL у index.html та style.css на images/ім’я_файлу.

## GitHub Pages
Створити репозиторій, завантажити index.html, style.css, script.js, каталог images та README.md. У Settings → Pages вибрати Deploy from a branch, main / (root), Save. Після публікації додати фактичні посилання на репозиторій і сайт у звіт.

Документація:
- https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout
- https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_flexible_box_layout
- https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries
- https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation
