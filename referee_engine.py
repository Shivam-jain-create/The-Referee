def compare_cloud_options(budget, traffic, team_size, priority):
    options = [
        {
            "Name": "AWS EC2",
            "Cost": "Medium",
            "Scalability": "Manual",
            "Control": "High",
            "Best For": "Predictable traffic"
        },
        {
            "Name": "AWS Lambda",
            "Cost": "Low",
            "Scalability": "Automatic",
            "Control": "Low",
            "Best For": "Unpredictable traffic"
        }
    ]

    if budget == "Low" and traffic == "High":
        recommendation = "AWS Lambda"
        reason = (
            "Lambda automatically scales with traffic and follows pay-per-use pricing, "
            "which makes it ideal for high traffic with a limited budget."
        )
    else:
        recommendation = "AWS EC2"
        reason = (
            "EC2 offers more control and predictable performance, "
            "which is better suited for stable workloads."
        )

    return options, recommendation, reason

