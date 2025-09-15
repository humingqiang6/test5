#
# Cookbook:: default
# Recipe:: install_nginx
#
# Copyright:: 2023, The Authors, All Rights Reserved.

# Установка пакета nginx
package 'nginx' do
  action :install
end

# Запуск и включение сервиса nginx
service 'nginx' do
  action [:enable, :start]
end