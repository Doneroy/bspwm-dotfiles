from shell import run


class Daemons:
    @staticmethod
    def enable_all_daemons():
        Daemons.__enable_network_daemon()
        Daemons.__enable_bluetooth_daemon()
        Daemons.__enable_mpd_daemon()
        Daemons.__enable_docker_daemon()

    @staticmethod
    def __enable_docker_daemon():
        run("sudo systemctl enable docker.service", "Автозапуск docker.service")
        run("sudo systemctl start docker.service", "Запуск docker.service")
        run("sudo usermod -aG docker $USER", "Пользователь в группе docker (без sudo)")

        
    @staticmethod
    def __enable_mpd_daemon():
        # mpd - пользовательский демон, поэтому запускается без sudo,
        # иначе systemctl --user не может подключиться к сессионной шине D-Bus
        run("systemctl --user enable mpd", "Автозапуск демона mpd")

    @staticmethod
    def __enable_network_daemon():
        run("sudo systemctl enable NetworkManager", "Автозапуск NetworkManager")

    @staticmethod
    def __enable_bluetooth_daemon():
        run("sudo systemctl enable bluetooth.service", "Автозапуск bluetooth.service")
        run("sudo systemctl start bluetooth.service", "Запуск bluetooth.service")
