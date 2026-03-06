#!/bin/bash

setup() {
    mkdir folder
    mkdir folder/subfolder1 folder/subfolder2

    touch folder/subfolder1/file1 folder/subfolder1/file2 folder/subfolder1/file3
    touch folder/subfolder2/file4 folder/subfolder2/file5 folder/subfolder2/file6
}

clean() {
    rm -rf folder
}

print_trace() {
    echo "Usage:"
    echo "  - $0 [clean | setup]"
}

if [ -z $1 ]; then
    print_trace
    exit 1
fi

case $1 in
    clean)
        clean
    ;;
    setup)
        setup
    ;;
esac
