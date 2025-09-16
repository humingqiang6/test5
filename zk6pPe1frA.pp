# Apache Installation Manifest
# This Puppet manifest installs and configures Apache web server

class apache_install {
  # Ensure Apache package is installed
  package { 'apache2':
    ensure => installed,
  }

  # Ensure Apache service is running and enabled
  service { 'apache2':
    ensure     => running,
    enable     => true,
    hasrestart => true,
    hasstatus  => true,
    require    => Package['apache2'],
  }
}

# Apply the apache_install class
include apache_install