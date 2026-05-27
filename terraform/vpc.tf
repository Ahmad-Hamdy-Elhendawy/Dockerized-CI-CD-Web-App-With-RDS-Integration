data "aws_availability_zones" "available" {
  state = "available"
}

resource "aws_vpc" "main" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name = "music-app-vpc"
  }
}

resource "aws_internet_gateway" "main" {
  vpc_id = aws_vpc.main.id
  tags = {
    Name = "music-app-igw"
  }
}

resource "aws_subnet" "load_balancer_0" {
  cidr_block              = "10.0.1.0/24"
  vpc_id                  = aws_vpc.main.id
  availability_zone       = data.aws_availability_zones.available.names[0]
  map_public_ip_on_launch = true

  tags = {
    Name = "music-app-lb-0"
  }
}

resource "aws_subnet" "load_balancer_1" {
  cidr_block              = "10.0.2.0/24"
  vpc_id                  = aws_vpc.main.id
  availability_zone       = data.aws_availability_zones.available.names[1]
  map_public_ip_on_launch = true

  tags = {
    Name = "music-app-lb-1"
  }
}

resource "aws_subnet" "ecs_0" {
  cidr_block              = "10.0.10.0/24"
  vpc_id                  = aws_vpc.main.id
  availability_zone       = data.aws_availability_zones.available.names[0]
  map_public_ip_on_launch = false

  tags = {
    Name = "music-app-ecs-0"
  }
}

resource "aws_subnet" "ecs_1" {
  cidr_block              = "10.0.11.0/24"
  vpc_id                  = aws_vpc.main.id
  availability_zone       = data.aws_availability_zones.available.names[1]
  map_public_ip_on_launch = false

  tags = {
    Name = "music-app-ecs-1"
  }
}

resource "aws_subnet" "database_0" {
  cidr_block              = "10.0.20.0/24"
  vpc_id                  = aws_vpc.main.id
  availability_zone       = data.aws_availability_zones.available.names[0]
  map_public_ip_on_launch = false

  tags = {
    Name = "music-app-db-0"
  }
}

resource "aws_subnet" "database_1" {
  cidr_block              = "10.0.21.0/24"
  vpc_id                  = aws_vpc.main.id
  availability_zone       = data.aws_availability_zones.available.names[1]
  map_public_ip_on_launch = false

  tags = {
    Name = "music-app-db-1"
  }
}

