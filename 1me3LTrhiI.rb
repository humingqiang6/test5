# Chef recipe to create a user
# File name: 1me3LTrhiI.rb

# Create a new user named 'myuser'
user 'myuser' do
  comment 'My Test User'
  uid 1001
  gid 1001
  home '/home/myuser'
  shell '/bin/bash'
  password '$1$xyz$wHSvF4Ryq9p824kYj44gG0' # This is just an example, normally you'd use a real encrypted password
  action :create
end