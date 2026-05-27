resource "aws_ecr_repository" "music-image" {
  name = "music-image"

  image_scanning_configuration {
    scan_on_push = true
  }
}