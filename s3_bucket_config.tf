resource "aws_s3_bucket" "my_bucket" {
  bucket = "my-unique-bucket-name-12345" # Change this to your desired bucket name

  tags = {
    Name        = "My S3 Bucket"
    Environment = "Dev"
  }
}

# Block public access to the bucket
resource "aws_s3_bucket_public_access_block" "example" {
  bucket = aws_s3_bucket.my_bucket.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# Enable versioning on the bucket
resource "aws_s3_bucket_versioning" "versioning_example" {
  bucket = aws_s3_bucket.my_bucket.id
  versioning_configuration {
    status = "Enabled"
  }
}