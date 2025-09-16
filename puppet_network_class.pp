class Puppet::Network {
  # Ресурс для управления файлом конфигурации сети
  file { '/etc/network/interfaces':
    ensure  => file,
    owner   => 'root',
    group   => 'root',
    mode    => '0644',
    content => template('puppet/network/interfaces.erb'),
  }

  # Ресурс для управления состоянием сетевого интерфейса
  exec { 'restart_networking':
    command     => '/etc/init.d/networking restart',
    refreshonly => true,
    subscribe   => File['/etc/network/interfaces'],
  }

  # Пример ресурса для установки IP адреса на интерфейс
  # Этот ресурс будет работать только если у вас установлен пакет iproute2
  exec { 'set_ip_address':
    command => "ip addr add ${ipaddress} dev ${interface}",
    onlyif  => "ip addr show dev ${interface} | grep -q 'inet ${ipaddress}'",
    require => Package['iproute2'],
  }
}