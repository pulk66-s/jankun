#!/bin/bash

curl http://localhost:8080/job/Jankun/buildWithParameters \
    --user admin:<JENKINS_TOKEN> \
    --form project.zip=@/home/me-an-intellectual/Perso/test/test.zip
