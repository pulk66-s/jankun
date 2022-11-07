import jenkins
import sys
import os
import dotenv

def too_few_args():
    print("Usage: python3 JobGenerator.py <name> <filename>")
    sys.exit(1)

def init_config():
    dotenv.load_dotenv()

def main(av):
    if len(av) != 3:
        too_few_args()
    init_config()
    name: str = av[1]
    filename: str = av[2]
    with open(filename, "r") as f:
        server = jenkins.Jenkins(
            url=os.getenv("JENKINS_URL"),
            username=os.getenv("JENKINS_USERNAME"),
            password=os.getenv("JENKINS_PASSWORD")
        )
        server.create_job(name, f.read())

if __name__ == "__main__":
    main(sys.argv)
