import subprocess
import logging
from typing import List, Dict, Any


class Puppet:
    """
    Класс для настройки сети в Linux системах с помощью Puppet.
    """

    def __init__(self, log_file: str = "network_puppet.log"):
        """
        Инициализация класса Puppet.

        Args:
            log_file (str): Путь к файлу для логирования.
        """
        self.logger = self._setup_logger(log_file)

    def _setup_logger(self, log_file: str) -> logging.Logger:
        """
        Настройка логирования.

        Args:
            log_file (str): Путь к файлу для логирования.

        Returns:
            logging.Logger: Настроенный логгер.
        """
        logger = logging.getLogger("NetworkPuppet")
        logger.setLevel(logging.INFO)
        
        # Очистка предыдущих обработчиков
        logger.handlers.clear()
        
        handler = logging.FileHandler(log_file)
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        
        return logger

    def configure_interface(self, interface: str, ip: str, netmask: str, gateway: str = None) -> bool:
        """
        Настройка сетевого интерфейса.

        Args:
            interface (str): Имя интерфейса (например, eth0).
            ip (str): IP-адрес.
            netmask (str): Маска подсети.
            gateway (str, optional): Шлюз по умолчанию.

        Returns:
            bool: True при успешной настройке, False при ошибке.
        """
        try:
            # Отключаем интерфейс
            subprocess.run(["sudo", "ip", "link", "set", interface, "down"], check=True)
            
            # Настраиваем IP и маску
            subprocess.run(["sudo", "ip", "addr", "add", f"{ip}/{netmask}", "dev", interface], check=True)
            
            # Включаем интерфейс
            subprocess.run(["sudo", "ip", "link", "set", interface, "up"], check=True)
            
            # Настраиваем шлюз, если указан
            if gateway:
                subprocess.run(["sudo", "ip", "route", "add", "default", "via", gateway], check=True)
            
            self.logger.info(f"Интерфейс {interface} успешно настроен: IP={ip}, маска={netmask}, шлюз={gateway}")
            return True
            
        except subprocess.CalledProcessError as e:
            self.logger.error(f"Ошибка настройки интерфейса {interface}: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Неожиданная ошибка при настройке интерфейса {interface}: {e}")
            return False

    def configure_dns(self, dns_servers: List[str]) -> bool:
        """
        Настройка DNS серверов.

        Args:
            dns_servers (List[str]): Список DNS серверов.

        Returns:
            bool: True при успешной настройке, False при ошибке.
        """
        try:
            # Создаем резервную копию файла resolv.conf
            subprocess.run(["sudo", "cp", "/etc/resolv.conf", "/etc/resolv.conf.backup"], check=True)
            
            # Формируем содержимое нового файла resolv.conf
            dns_content = "\n".join([f"nameserver {server}" for server in dns_servers])
            dns_content = f"# Created by NetworkPuppet\n{dns_content}\n"
            
            # Записываем новый файл resolv.conf
            with open("/tmp/resolv.conf.new", "w") as f:
                f.write(dns_content)
            
            subprocess.run(["sudo", "mv", "/tmp/resolv.conf.new", "/etc/resolv.conf"], check=True)
            
            self.logger.info(f"DNS серверы успешно настроены: {dns_servers}")
            return True
            
        except subprocess.CalledProcessError as e:
            self.logger.error(f"Ошибка настройки DNS: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Неожиданная ошибка при настройке DNS: {e}")
            return False

    def apply_firewall_rules(self, rules: List[Dict[str, Any]]) -> bool:
        """
        Применение правил фаервола.

        Args:
            rules (List[Dict[str, Any]]): Список правил фаервола.

        Returns:
            bool: True при успешном применении, False при ошибке.
        """
        try:
            # Очищаем существующие правила
            subprocess.run(["sudo", "iptables", "-F"], check=True)
            
            # Применяем новые правила
            for rule in rules:
                cmd = ["sudo", "iptables", "-A", rule["chain"]]
                
                if "protocol" in rule:
                    cmd.extend(["-p", rule["protocol"]])
                
                if "port" in rule:
                    cmd.extend(["--dport", str(rule["port"])])
                
                if "source" in rule:
                    cmd.extend(["-s", rule["source"]])
                
                if "destination" in rule:
                    cmd.extend(["-d", rule["destination"]])
                
                cmd.extend(["-j", rule["target"]])
                
                subprocess.run(cmd, check=True)
            
            # Сохраняем правила
            subprocess.run(["sudo", "iptables-save"], check=True)
            
            self.logger.info("Правила фаервола успешно применены")
            return True
            
        except subprocess.CalledProcessError as e:
            self.logger.error(f"Ошибка применения правил фаервола: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Неожиданная ошибка при применении правил фаервола: {e}")
            return False

    def status(self) -> Dict[str, Any]:
        """
        Получение статуса сети.

        Returns:
            Dict[str, Any]: Информация о сетевых интерфейсах и маршрутах.
        """
        try:
            # Получаем информацию об интерфейсах
            interfaces_result = subprocess.run(
                ["ip", "addr", "show"], 
                capture_output=True, 
                text=True, 
                check=True
            )
            
            # Получаем информацию о маршрутах
            routes_result = subprocess.run(
                ["ip", "route", "show"], 
                capture_output=True, 
                text=True, 
                check=True
            )
            
            status_info = {
                "interfaces": interfaces_result.stdout,
                "routes": routes_result.stdout
            }
            
            self.logger.info("Статус сети успешно получен")
            return status_info
            
        except subprocess.CalledProcessError as e:
            self.logger.error(f"Ошибка получения статуса сети: {e}")
            return {}
        except Exception as e:
            self.logger.error(f"Неожиданная ошибка при получении статуса сети: {e}")
            return {}


if __name__ == "__main__":
    # Пример использования класса Puppet
    puppet = Puppet()
    
    # Настройка интерфейса
    puppet.configure_interface("lo", "127.0.0.1", "8", "127.0.0.1")
    
    # Настройка DNS
    puppet.configure_dns(["8.8.8.8", "1.1.1.1"])
    
    # Применение правил фаервола
    firewall_rules = [
        {"chain": "INPUT", "protocol": "tcp", "port": 22, "target": "ACCEPT"},
        {"chain": "INPUT", "protocol": "icmp", "target": "ACCEPT"},
        {"chain": "INPUT", "target": "DROP"}
    ]
    puppet.apply_firewall_rules(firewall_rules)
    
    # Получение статуса
    status = puppet.status()
    print(status)