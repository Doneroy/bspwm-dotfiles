
BASE_PACKAGES = [
    "ffmpegthumbnailer", "tumbler",  # Создает миниатюры в thunar 1
    "lsd",  # Расширенная версия ls 1
    "alacritty",  # Эмулятор терминала 1
    "bat",  # Улучшенная версия cat 1
    "evince",  # Читалка PDF 1
    "xdotool",  # Dependency for ~/bin/cursor_tracker.sh 1 
    "mesa", "lib32-mesa", "vulkan-intel",  # Intel UHD (i5-12450H): OpenGL iris + Vulkan ANV + 32-bit 1
    "nvidia", "nvidia-utils", "lib32-nvidia-utils",  # RTX 4060 Laptop: проприетарный драйвер 1
    "nvidia-prime",  # prime-run для оффлоада на NVIDIA 1
    "intel-media-driver", "libva-utils",  # HW-декод видео на встройке (mpv, firefox) 1 
    "mesa-utils", "vulkan-tools",  # glxinfo / vulkaninfo для проверки 1
    "nvtop", # Позволяет посмотреть нагрузку на GPU в режиме терминала 1
    "npm",  # Зависимость для других компонентов 1
    "brightnessctl",  # Используется для управления яркостью (bin/brightness) 1
    "kitty",  # Зависимость nvim для images.lua 1
    "gvfs", "gvfs-mtp",  # Поддержка MTP протокола, монтирование Android через USB 1
    "automake", "make", "cmake", "autoconf",  # Автоматическое создание Makefile 1 
    "bluez", "bluez-utils",  # Пакеты для модуля блютуз 1
    "dunst",  # Демон уведомлений 1
    "fakeroot",  # Создает фейковое окружение 1
    "feh",  # Просмотр и работа с изображениями 1
    "firefox",  # Основной Браузер 1
    "fish",  # Shell для работы с терминалом 1
    "thunar-archive-plugin",  # Поддержка архивов в thunar 1
    "gzip", "p7zip", "unrar", "zip", "unzip", "xarchiver",  # Работа с архивами 1
    "gedit",  # Редактор текста 1
    "htop", "btop",  # Системные мониторы 1
    "thunar",  # Файловый менеджер 1
    "zathura", "zathura-djvu", "zathura-pdf-mupdf",  # Просмотр PDF, DJVU, EPUB файлов 1
    "picom",  # Композитор для отрисовки анимаций 1
    "nitrogen",  # Выбор обоев из графического интерфейса 1
    "pavucontrol",  # Управление звуком с графического интерфейса 1
    "fastfetch",  # Вывод информации о системе и железе 1
    "rofi", "rofi-calc", "rofi-emoji",  # Меню приложений + доп.плагины 1
    "mat2",  # Очистка метаданных изображения 1
    "ranger",  # Консольный файловый менеджер 1
    "calcurse",  # Консольный календарь 1
    "ttf-jetbrains-mono", "ttf-jetbrains-mono-nerd",  # Базовые шрифты 1
    "ttf-fira-code", "ttf-iosevka-nerd",  # Базовые шрифты 1
    "libreoffice",  # Приложения офиса 1
    "tree",  # Отобразить дерево  1
    "sudo",  # Выполнение команд с правами root  1
    "ffmpeg",  # Утилита для работы с медиа  1
    "polybar",  # Верхняя панель с рабочими столами и управлением системой 1
    "gcc", "clang",  # Компилятор языка С и пакет для поддержки языка 1
    "git",  # Система контроля версий 1
    "gpick",  # Определить цвета. Необходимо для встроенного софта из bin/ 1
    "wget",  # Получить файлы с использованием HTTP/S, FTP 1 
    "pamixer",  # Микшер командной строки Pulseaudio 1
    "pulseaudio-alsa",  # Управление ALSA 1
    "ueberzug",  # Используется для отображения превью изображений и прочего медиа-контента 1
    "xclip",  # Работа с буфером обмена используя терминал 1
    "reflector",  # Получить последний список зеркал 1
    "slop",  # Получить координаты клика мыши 1
    "nano",  # Консольный редактор текста 1
    "lxappearance",  # Управления темами, иконками 1 
    "papirus-icon-theme",  # Пак иконок для окружения 1 
    "imagemagick",  # Набор консольных утилит для редактирования изображений / TODO: Зависимость от nvim 1 
    "ncmpcpp", "mpd",  # Клиент для работы с медиа 1
    "mpc",  # Минималистичный интерфейс командной строки для MPD 1
    "mpv",  # Просмотр видео 1 
    "alsa-plugins", "alsa-utils",  # Плагины и утилиты для Alsa 1
    "network-manager-applet", # 1
    "gparted",  # Работа с носителями в системе 1
    "intel-ucode",  # Микрокод для процессоров intel 1 
    "usbutils",  # Утилиты для работы с USB-устройствами 1 
    "sshfs",  # Монтирование удаленных SSH каталогов локально 1 
    "openssh",  # Набор программ для поддержки SSH 1 
    "shellcheck",  # Инструмент для анализа сценариев оболочки 1
    "noto-fonts-emoji",  # Для отображения emoji в rofi-menu 1
    "noto-fonts-cjk",  # Для отображения emoji в rofi-menu 1
    "gthumb",  # Просмотр и редактирование изображений 1 
    "gnome-disk-utility",  # Просмотр и редактирование дисков 1
    "docker", "docker-compose", # 1
]

DEV_PACKAGES = [
    "timeshift",  # Софт для бэкапов 1
    "pinta",  # Софт для рисования 1 
    "kdenlive",  # Монтаж видео 1
    "lazygit",  # Удобный интерфейс для управления git 1
    "gdb", "pkg-config",  # C/C++ 1
    "filezilla",  # Работа с FTP из графической среды 1
    "xfce4-settings",  # Зависимость для thunar и thunar actions 1
    "keepassxc",  # Защищенный менеджер паролей 1
    "audacity",  # Работа со звуком 1
    "bleachbit",  # Софт для шрединга файлов и безопасной очистки системы 1
    "neovim",  # Консольный редактор кода 1
    "obs-studio",  # Запись видео и управление трансляциями 1
    "yt-dlp",  # Утилита для работы с youtube 1
    "deluge-gtk",  # Торрент клиент 1
    "flameshot",  # Программа для скриншотов 1
    "sqlitebrowser",  # Работа с SQLite базами 1
    "obsidian",  # Работа с заметками 1
    "python-pip",  # Система управления пакетами Python 1
    "bpython",  # Выполнение Python кода построчно 1
    "ipython",  # Интерактивный режим Python 1
    "cloc",  # Посчитать количество строк кода 1
    "hexyl",  # Hex дампер 1
]

AUR_PACKAGES = [
    "ayugram-desktop-bin", # tg 1 
    "vscodium-bin", # Vscodium 1
    "lazydocker",  # Удобный интерфейс для управления docker 1
    "greenclip",  # Демон истории буфера обмена для rofi-меню (bin/clipboard-menu) 1
    "cava",  # Вывод спектра для музыки 1
    "i3lock-color",  # Используется для блокировки экрана 1
    "ptpython",  # Выполнение Python кода построчно 1
    "ttf-symbola",  # Для отображения emoji в rofi-menu 1
    "hyx",  # Редактирование и просмотр Hex внутри файла 1
    "arttime-git",  # Консольный таймер и секундомер 1
    "bluetuith",  # TUI менеджер управления bluetooth 1
    "rofi-bluetooth-git",  # Управление bluetooth в rofi 1
    "anki",  # Программа для запоминания материала через карточки 1
]

