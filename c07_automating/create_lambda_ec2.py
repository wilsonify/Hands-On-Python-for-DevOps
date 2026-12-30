import boto3 

from botocore.config import Config

from botocore.exceptions import ClientError

ec2 = boto3.client(
    'ec2',
    config=Config(connect_timeout=5, read_timeout=10),
) 

  

def lambda_handler(event, context): 

    instance_size = event['instance_size'] 

  

    try:
        response = ec2.run_instances( 

            ImageId='<INSERT_AMI_HERE>', 

            InstanceType=instance_size, 

            MinCount=1, 

            MaxCount=1, 

            SecurityGroupIds=['<INSERT_SECURITY_GROUP_HERE'], 

            SubnetId='<INSERT_SUBNET_HERE>' 

        ) 
    except ClientError as error:
        print(f"Could not create the EC2 instance: {error}")
        response = None 

  

    return response 
