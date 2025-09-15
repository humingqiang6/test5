# Chef recipe to create a user
user 'testuser' do
  comment 'Test User'
  uid 1001
  gid 1001
  home '/home/testuser'
  shell '/bin/bash'
  password '$1$xyz$wHSQ7PqeG3rYpA4/R7K8x/'
  action :create
end