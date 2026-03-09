#!/bin/bash

setup() {
    mkdir folder
    mkdir folder/subfolder1 folder/subfolder2

    touch folder/subfolder1/file1 folder/subfolder1/file2 folder/subfolder1/file3
    touch folder/subfolder2/file4 folder/subfolder2/file5 folder/subfolder2/file6
    
    # Create test data files
    # Create a file with multiple lines containing GIL
    cat > folder/data <<'EOF'
ABCDEFGHIJKLMNOPQRSTUVWXYZ
GILMORE TEST DATA LINE
ANOTHER LINE WITH GIL KEYWORD
RANDOM CONTENT HERE
GILGAMESH AND MORE GIL REFERENCES
MORE TEST LINES
EOF

    # Create small data file
    echo "Small test data content" > folder/small_data
    
    # Create medium data file
    for i in {1..100}; do
        echo "Medium data line $i with some content" >> folder/medium_data
    done
    
    # Create a simple C source file
    cat > folder/divz.c <<'EOF'
#include <stdio.h>

int main() {
    int a = 10;
    int b = 0;
    int c = a / b; // Division by zero
    return 0;
}
EOF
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
