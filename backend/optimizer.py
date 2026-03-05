def analyze_instances(instances):

    results = []

    for i in instances:

        cpu = i["cpu_usage"]

        if cpu < 10:
            recommendation = "Stop instance (idle)"
        elif cpu < 30:
            recommendation = "Downsize instance"
        else:
            recommendation = "Healthy usage"

        results.append({
            "instance_id": i["instance_id"],
            "cpu_usage": cpu,
            "status": i["status"],
            "recommendation": recommendation
        })

    return results
