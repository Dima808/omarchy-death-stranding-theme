# Omarchy Death Stranding Theme

Тёмная тема для [Omarchy](https://omarchy.org/) в духе Death Stranding: глубокий чёрный фон, золотая «хиральная нить» и голубой сигнал сканера. Внутри четыре фона, нарисованные с нуля.

![Превью](preview.png)

## Установка

```bash
omarchy theme install https://github.com/Dima808/omarchy-death-stranding-theme
```

Или через меню: **Style → Theme → Install** и вставить ссылку на репозиторий. Тема появится под именем `death-stranding`.

## Что внутри

| Файл | Что делает |
|---|---|
| `colors.toml` | палитра; из неё Omarchy сам собирает цвета терминалов, btop, Neovim, VS Code, Chromium и других программ |
| `shell.toml` | бар, меню, лаунчер, уведомления, экран блокировки |
| `icons.theme` | набор иконок (`breeze-dark`) |
| `backgrounds/` | 4 фона 1920×1200: Network, Weather Front, Strand, Scanner |
| `preview.png` | превью |

### Палитра

| | Цвет | |
|---|---|---|
| Фон | `#0b0d0f` | почти чёрный |
| Акцент | `#f2a83b` | хиральное золото |
| Сигнал | `#7fd8f2` | голубой сканер |
| Текст | `#e4e6e3` | |
| Приглушённый | `#6a747a` | |

## Анимированная «нить» (по желанию)

В теме, установленной из git, Omarchy из соображений безопасности не выполняет Lua-файлы, поэтому анимации окон и вращающаяся золото-голубая рамка лежат отдельно, в [`extras/hyprland.lua`](extras/hyprland.lua). Включить их можно вручную:

```bash
cp ~/.config/omarchy/themes/death-stranding/extras/hyprland.lua ~/.config/hypr/death_stranding.lua
echo 'require("hypr.death_stranding")' >> ~/.config/hypr/hyprland.lua
hyprctl reload
```

Эти настройки останутся и после смены темы. Чтобы их убрать, удалите строку `require("hypr.death_stranding")` из `~/.config/hypr/hyprland.lua`.

## Фоны

Все фоны сгенерированы скриптом [`tools/generate-backgrounds.py`](tools/generate-backgrounds.py) (Python, numpy, matplotlib). Можно перегенерировать их под своё разрешение:

```bash
python3 tools/generate-backgrounds.py ./backgrounds
```

## Виджеты со скриншота

HUD-виджеты рабочего стола, бар и остальные настройки со скриншота не входят в тему. Они лежат в отдельном репозитории с моими дотфайлами: [Dima808/omarchy-dotfiles](https://github.com/Dima808/omarchy-dotfiles).

## Дисклеймер

Это фанатская тема. Она не связана с Kojima Productions и Sony Interactive Entertainment, все названия принадлежат их владельцам. Ассетов игры в репозитории нет.

## Лицензия

[MIT](LICENSE)
