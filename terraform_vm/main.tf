resource "aws_instance" "example_vm" {
  # Идентификатор AMI для Amazon Linux 2 в регионе us-east-1
  ami           = var.ami_id
  instance_type = var.instance_type

  # Имя ключевой пары для SSH-доступа
  key_name = "my-key-pair"

  # Идентификаторы групп безопасности
  vpc_security_group_ids = ["sg-0123456789abcdef0"]

  # Теги для идентификации ресурса
  tags = {
    Name = "Example-VM"
    Environment = "Dev"
  }

  # Блок корневого хранилища
  root_block_device {
    volume_type = "gp3"
    volume_size = 20
  }
}