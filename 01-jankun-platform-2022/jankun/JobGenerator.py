import jenkins

server = jenkins.Jenkins("http://localhost:8080", username="admin", password="<JENKINS_PASSWORD>")
server.create_job("empty", open("empty.xml").read())
