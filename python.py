import boto3

# Create EC2 client
ec2 = boto3.client("ec2")

# Launch instance
response = ec2.run_instances(
    ImageId="ami-0c55b159cbfafe1f0",  # Amazon Linux 2 AMI
    InstanceType="t2.micro",
    KeyName="my-key",                 # Replace with your key pair
    MinCount=1,
    MaxCount=1,
    SecurityGroupIds=["sg-0123456789abcdef0"],
    SubnetId="subnet-0123456789abcdef0",
    TagSpecifications=[
        {"ResourceType": "instance", "Tags": [{"Key": "Name", "Value": "MyServer"}]}
    ]
)

print("Launched instance:", response["Instances"][0]["InstanceId"])

