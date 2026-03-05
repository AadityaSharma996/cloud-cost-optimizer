resource "aws_instance" "cost_optimizer_server" {

  ami           = "ami-0c7217cdde317cfec"
  instance_type = var.instance_type

  security_groups = [aws_security_group.cost_optimizer_sg.name]

  iam_instance_profile = aws_iam_instance_profile.cost_optimizer_profile.name

  tags = {
    Name = var.instance_name
  }

}
