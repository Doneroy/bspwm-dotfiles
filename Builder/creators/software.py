from shell import run


class AurBuilder:
    @staticmethod
    def build():
        run("git -C /tmp clone https://aur.archlinux.org/yay.git", "Клонирование yay")
        run("cd /tmp/yay && makepkg -si", "Сборка и установка yay")


class FirefoxCustomize:
    @staticmethod
    def build():
        run("timeout 10 firefox --headless", "Первый запуск Firefox (создание профиля)")
        run("sh firefox/install.sh", "Установка стилей Firefox")

class VSCodiumCustomize:
    @staticmethod
    def build():
        run("codium --install-extension pkief.material-icon-theme", "VSCodium: Material Icon Theme")
        run("codium --install-extension metaphore.kanagawa-vscode-color-theme", "VSCodium: Kanagawa Flavors")
        run("codium --install-extension sleistner.vscode-fileutils", "VSCodium: File Utils")
