<h1 align="center">
  VKExport 📄

  [RUS](#-что-это) // [ENG](#-what-is-it)
</h1>

<h1 align="center">
  <a href="#rus"><b>RUS</b></a>
</h1>

# 📄 Что это?

VKExport позволяет экспортировать данные в файл JSON с личной страницы ВК или другого человека.

## ✅ Экспорт доступен для
* Данных профиля <kbd>[users.get](https://vk.com/dev/users.get)</kbd>
* Документов <kbd>[docs.get](https://vk.com/dev/docs.get)</kbd>
* Друзей <kbd>[friends.get](https://vk.com/dev/friends.get)</kbd>
* Подарков <kbd>[gifts.get](https://vk.com/dev/gifts.get)</kbd>
* Заметок <kbd>[notes.get](https://vk.com/dev/notes.get)</kbd>
* Фотографий <kbd>[photos.getAll](https://vk.com/dev/photos.getAll)</kbd>
* Историй <kbd>[stories.get](https://vk.com/dev/stories.get)</kbd>
* Видео <kbd>[video.get](https://vk.com/dev/video.get)</kbd> с комментариями <kbd>[video.getComments](https://vk.com/dev/video.getComments)</kbd>
* Подписчиков <kbd>[users.getFollowers](https://vk.com/dev/users.getFollowers)</kbd>
* Групп и публичных страниц <kbd>[groups.get](https://vk.com/dev/groups.get)</kbd>
* Маркета (магазина) <kbd>[market.get](https://vk.com/dev/market.get)</kbd>
* Постов на стене <kbd>[wall.get](https://vk.com/dev/wall.get)</kbd> с комментариями <kbd>[wall.getComments](https://vk.com/dev/wall.getComments)</kbd>
* Сообщений <kbd>[messages.getById](https://vk.com/dev/messages.getById)</kbd>
* Комментарии под фото <kbd>[photos.getAllComments](https://vk.com/dev/photos.getAllComments)</kbd>

## ⚙️ Использование
1) Скачайте скрипт
2) Установите пакеты, используя команду `pip install -r requirements.txt`
3) Скопируйте `.env.example` в `.env`, укажите в нём токен в `VK_TOKEN=...` и включите нужные разделы парсинга. Запустите скрипт командой `python collector.py durov -sf -v`

Команда `python collector.py -h` показана ниже

```
usage: collector.py [-h] [-a API] [-sf] [-v] id

usage: collector.py durov -a 5.82 -sf -v

positional arguments:
  id                    Page ID or user domain

options:
  -h, --help            show this help message and exit
  -a API, --api API     API version
  -sf, --singlefile     Save result in single file
  -v, --verbose         Increase output verbosity
```

### 📍 Аргументы
`id` — идентификатор или домен страницы (например, `1`, `id1` или `durov`). Домен разрешается через VK API; для сообщества используется отрицательный ID.

`-a, --api` — версия API VK. По умолчанию: `5.82`.

`-sf, --singlefile` - Сохранение результата в одном файле. По умолчанию, каждый метод сохраняется в отдельный файл

`-v, --verbose` — Показать подробности

### Настройка разделов парсинга
Скопируйте `.env.example` в `.env`. Укажите токен VK API в `VK_TOKEN=...` и задайте для каждого метода `True` (включить) или `False` (отключить). Например, чтобы парсить только фотографии и стену, оставьте `PARSE_PHOTOS_GET_ALL=True` и `PARSE_WALL_GET=True`, а остальные значения переключите на `False`. Файл `.env` содержит секретный токен и не должен публиковаться. В `.env.example` все методы включены; если переменная `PARSE_...` не указана в `.env` или окружении, метод выключен. Допустимы только точные значения `True` и `False`; переменные окружения имеют приоритет.

### 📦 Файлы результата
Без `-sf` скрипт создает каталог `export<id>_<timestamp>` с файлами `<тип>_<id>.json`. Каждый файл содержит ID страницы, время начала и завершения обработки и данные соответствующего раздела. С `-sf` создается файл `export<id>_<timestamp>.json` со всеми включенными разделами и временными метками.

## 🔌 Получение API токена

### ⚡ Использование готовых решений
Сервис [*vkhost.github.io*](https://vkhost.github.io/) позволяет в автоматическом режиме собрать URL и получить токен
1) Откройте [*vkhost.github.io*](https://vkhost.github.io/)
2) Выберите приложение. Например, можно выбрать Kate Mobile или VFeed 
3) Нажмите на выбранное приложение
4) Нажмите на  "Продолжить как" или "Разрешить"
5) Скопируйте часть URL начиная с `access_token= ` и заканчивая `&expires_in`
6) Вставьте токен в `.env` после `VK_TOKEN=`

Также можно использовать другие приложения или службы для получения токена.

<h3 align="center">
  <b>⚠️⚠️⚠️</b>
</h3>

После использования скрипта, **в целях безпопасности КРАЙНЕ рекомендуется удалить API токен**. Это можно сделать двумя способами: [отозвать права на используемое приложения для токена](https://vk.com/settings?act=apps), либо [сменить пароль](https://id.vk.com/account/#/security)

### 💪 Собственная сборка URL
Получить ключ доступа пользователя можно одним из этих способов:

- [*Implicit Flow*](https://dev.vk.com/ru/api/access-token/implicit-flow-user): для работы с API от имени пользователя в Javascript-приложениях и Standalone-клиентах (десктопных или мобильных).

- [*Authorization Code Flow*](https://dev.vk.com/ru/api/access-token/authcode-flow-user): для работы с API от имени пользователя с серверной стороны вашего сайта.

Дополнительную информацию можно найти в [*Общих сведениях*](https://dev.vk.com/ru/api/access-token/getting-started)

## ПРИМЕЧАНИЕ: Если JSON файл слишком большой, есть вероятность получить ошибку MemoryError. Чтобы исправить это, [установите x64 версию Python ](https://www.python.org/downloads/)

<h1 align="center">
  <a href="#eng"><b>ENG</b></a>
</h1>

## 📄 What is it?
VKExport allows you to export data in JSON file from personal or other VK pages

## Export available for
* Profile data <kbd>[users.get](https://vk.com/dev/users.get)</kbd>
* Documents <kbd>[docs.get](https://vk.com/dev/docs.get)</kbd>
* Friends <kbd>[friends.get](https://vk.com/dev/friends.get)</kbd>
* Gifts <kbd>[gifts.get](https://vk.com/dev/gifts.get)</kbd>
* Notes <kbd>[notes.get](https://vk.com/dev/notes.get)</kbd>
* Photos <kbd>[photos.getAll](https://vk.com/dev/photos.getAll)</kbd>
* Stories <kbd>[stories.get](https://vk.com/dev/stories.get)</kbd>
* Videos <kbd>[video.get](https://vk.com/dev/video.get)</kbd> with comments <kbd>[video.getComments](https://vk.com/dev/video.getComments)</kbd>
* Followers <kbd>[users.getFollowers](https://vk.com/dev/users.getFollowers)</kbd>
* Groups, public pages <kbd>[groups.get](https://vk.com/dev/groups.get)</kbd>
* Market items <kbd>[market.get](https://vk.com/dev/market.get)</kbd>
* Wall posts <kbd>[wall.get](https://vk.com/dev/wall.get)</kbd> with comments <kbd>[wall.getComments](https://vk.com/dev/wall.getComments)</kbd>
* Messages <kbd>[messages.getById](https://vk.com/dev/messages.getById)</kbd>
* Comments under photos <kbd>[photos.getAllComments](https://vk.com/dev/photos.getAllComments)</kbd>

## ⚙️ Usage
1) Download script
2) Install packages using `pip install -r requirements.txt`
3) Copy `.env.example` to `.env`, set `VK_TOKEN=...` and choose the parsing sections, then run `python collector.py durov -a 5.82 -sf -v`

The command `python collector.py -h` is shown below
```
usage: collector.py [-h] [-a API] [-sf] [-v] id

usage: collector.py durov -a 5.82 -sf -v

positional arguments:
  id                    Page ID or user domain

options:
  -h, --help            show this help message and exit
  -a API, --api API     API version
  -sf, --singlefile     Save result in single file
  -v, --verbose         Increase output verbosity
```

### 📍 Arguments
`id` - ID or page domain (e.g. `1`, `id1` or `durov`). Domains are resolved through the VK API; community IDs are negative.

`-a, --api API` - VK API version. Default: `5.82`.

`-sf, --singlefile ` - Save result in single file. Each file for method by default.

`-v, --verbose` - Increase output verbosity

### Parsing sections
Copy `.env.example` to `.env`. Set the VK API token in `VK_TOKEN=...`, then set each method to `True` (enabled) or `False` (disabled). For example, set `PARSE_PHOTOS_GET_ALL=True` and `PARSE_WALL_GET=True` and all other entries to `False` to parse only photos and wall posts. Keep `.env` private because it contains your token. All methods are enabled in `.env.example`. If a `PARSE_...` variable is missing from both `.env` and the environment, that method is disabled. Only the exact values `True` and `False` are accepted; environment variables take precedence.

### 📦 Output files
Without `-sf`, the script creates an `export<id>_<timestamp>` directory with one `<type>_<id>.json` file per enabled method. Each file contains the page ID, parsing start and finish times, and that section’s data. With `-sf`, it creates `export<id>_<timestamp>.json` with all enabled sections and timestamps.

## 🔌 Getting VK API token

### ⚡ Third party services
Service [*vkhost.github.io*](https://vkhost.github.io/) helps automatically bulid URL and get token
1) Visit [vkhost.github.io](https://vkhost.github.io/)
2) Choose app. It's better to use token from Kate Mobile or VFeed apps 
3) Click on app 
4) Click on "Continue as" or "Allow"
5) Copy the token value between `access_token=` and `&expires_in`
6) Put the token in `.env` after `VK_TOKEN=`

You can use other apps or services to get token.

<h3 align="center">
  <b>⚠️⚠️⚠️</b>
</h3>

After using the script **for security reasons, it is HIGHLY recommended to remove the API token**. It is possible to do in two ways: [*revoke app authorization which was used to obtain token*](https://vk.com/settings?act=apps), or [*change the password*](https://id.vk.com/account/#/security)

### 💪 Self-building URL

To get api token you can use one of them ways:

- [*Implicit Flow*](https://dev.vk.com/en/api/access-token/implicit-flow-user): to work with API on behalf of the user in Javascript applications and Standalone clients (desktop or mobile).

- [*Authorization Code Flow*](https://dev.vk.com/en/api/access-token/authcode-flow-user): to work with API on behalf of the user from the server side of your site.

You can find extra information at [*General information*](https://dev.vk.com/en/api/access-token/getting-started)

## NOTE: If result JSON file is too large, you can get MemoryError error. To avoid it, [install x64 Python version](https://www.python.org/downloads/)
