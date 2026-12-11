# Omarchy Death Stranding Theme

Тёмная тема для [Omarchy](https://omarchy.org/) в духе Death Stranding: глубокий чёрный фон, золотая «хиральная нить» и голубой сигнал сканера. Внутри четыре фона, нарисованные с нуля.

![Превью](preview.png)

*На превью также видны мои виджеты рабочего стола. Они не входят в тему.*

## Установка

```bash
omarchy theme install https://github.com/Dima808/omarchy-death-stranding-theme
```

Или через меню: **Style → Theme → Install** и вставить ссылку на репозиторий. Тема появится под именем `death-stranding`.

## Что внутри

| Файл | Что делает |
|---|---|
| `colors.toml` | палитра; из неё Omarchy сам собирает цвета терминалов, Neovim, VS Code, Chromium и других программ |
| `shell.toml` | бар, меню, лаунчер, уведомления, экран блокировки |
| `btop.theme` | своя тема для btop: золото и голубой сканер вместо автоматической |
| `icons.theme` | набор иконок (`breeze-dark`) |
| `backgrounds/` | 4 фона 1920×1200: Network, Weather Front, Strand, Scanner |
| `hyprland.lua` | анимации и вращающаяся рамка (включаются вручную, см. ниже) |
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

Анимации окон и вращающаяся золото-голубая рамка лежат в `hyprland.lua`. Omarchy из соображений безопасности не выполняет Lua из тем, установленных через git, поэтому их включают вручную:

```bash
cp ~/.config/omarchy/themes/death-stranding/hyprland.lua ~/.config/hypr/death_stranding.lua
echo 'require("hypr.death_stranding")' >> ~/.config/hypr/hyprland.lua
hyprctl reload
```

Чтобы выключить, удалите строку `require("hypr.death_stranding")` из `~/.config/hypr/hyprland.lua`.

## Дисклеймер

Это фанатская тема. Она не связана с Kojima Productions и Sony Interactive Entertainment, все названия принадлежат их владельцам. Ассетов игры в репозитории нет.

## Лицензия

[MIT](LICENSE)
