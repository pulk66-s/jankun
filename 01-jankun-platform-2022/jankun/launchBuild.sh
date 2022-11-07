#!/bin/bash

curl http://localhost:8080/job/testDefaultBinary/buildWithParameters \
    --user admin:<JENKINS_TOKEN> \
    --form bin=@/home/me-an-intellectual/Perso/test/Jankun/helloWorld/my_putstr \
    --form input=helloWorld \
    --form output=helloWorld

