resource "aws_iam_role" "cost_optimizer_role" {

  name = "cost-optimizer-role"

  assume_role_policy = jsonencode({

    Version = "2012-10-17"

    Statement = [
      {
        Effect = "Allow"

        Principal = {
          Service = "ec2.amazonaws.com"
        }

        Action = "sts:AssumeRole"
      }
    ]

  })

}


resource "aws_iam_policy" "cost_optimizer_policy" {

  name = "cost-optimizer-policy"

  policy = jsonencode({

    Version = "2012-10-17"

    Statement = [

      {
        Effect = "Allow"
        Action = [
          "ec2:DescribeInstances"
        ]
        Resource = "*"
      },

      {
        Effect = "Allow"
        Action = [
          "cloudwatch:GetMetricStatistics"
        ]
        Resource = "*"
      }

    ]

  })

}


resource "aws_iam_role_policy_attachment" "attach_policy" {

  role       = aws_iam_role.cost_optimizer_role.name
  policy_arn = aws_iam_policy.cost_optimizer_policy.arn

}


resource "aws_iam_instance_profile" "cost_optimizer_profile" {

  name = "cost-optimizer-instance-profile"
  role = aws_iam_role.cost_optimizer_role.name

}
