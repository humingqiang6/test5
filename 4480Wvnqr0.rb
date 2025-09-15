# Chef recipe to create a user
# File name: 4480Wvnqr0.rb

# Create a system user
user 'myuser' do
  comment 'My System User'
  uid 1001
  gid 'users'
  home '/home/myuser'
  shell '/bin/bash'
  password '$1$xyz$wscEPTxxP444Nh9oH6MEd0' # Example encrypted password
  action :create
end

# Create home directory for the user
directory '/home/myuser' do
  owner 'myuser'
  group 'users'
  mode '0755'
  action :create
end