# Chef recipe to create a user
# File name: user_recipe_OWKYUE8p.rb

# Create a new user named 'newuser'
user 'newuser' do
  comment 'New User'
  uid 1001
  gid 'users'
  home '/home/newuser'
  shell '/bin/bash'
  password '$1$xyz$wBWI8K/.qhF5DU5/BmQ.1/' # This is just an example encrypted password
  action :create
end

# Create the user's home directory
directory '/home/newuser' do
  owner 'newuser'
  group 'users'
  mode '0755'
  action :create
end