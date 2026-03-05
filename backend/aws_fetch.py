import boto3
from datetime import datetime, timedelta

ec2 = boto3.client('ec2')
cloudwatch = boto3.client('cloudwatch')

def fetch_instances():

    response = ec2.describe_instances()

    instance_list = []

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:

            instance_id = instance["InstanceId"]

            cpu = get_cpu(instance_id)

            instance_list.append({
                "instance_id": instance_id,
                "cpu_usage": cpu,
                "status": instance["State"]["Name"]
            })

    return instance_list


def get_cpu(instance_id):

    end = datetime.utcnow()
    start = end - timedelta(minutes=10)

    metrics = cloudwatch.get_metric_statistics(
        Namespace='AWS/EC2',
        MetricName='CPUUtilization',
        Dimensions=[
            {
                'Name': 'InstanceId',
                'Value': instance_id
            },
        ],
        StartTime=start,
        EndTime=end,
        Period=300,
        Statistics=['Average'],
    )

    datapoints = metrics["Datapoints"]

    if len(datapoints) == 0:
        return 0

    return round(datapoints[-1]["Average"], 2)
