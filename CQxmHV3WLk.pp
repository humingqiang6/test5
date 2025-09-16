# Puppet manifest to install Apache
# Generated on September 16, 2025

class apache_install {
  package { 'apache2':
    ensure => installed,
  }

  service { 'apache2':
    ensure => running,
    enable => true,
    require => Package['apache2'],
  }
}

# Apply the class
include apache_install