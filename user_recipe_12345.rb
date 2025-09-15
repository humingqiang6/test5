# Chef recipe to create a user
user 'example_user' do
  comment 'Example User'
  uid 1234
  gid 'users'
  home '/home/example_user'
  shell '/bin/bash'
  password '$1$xyz$encrypted_password_hash' # Example hash, replace with a real one
  action :create
end