#!/bin/dash
# ==============================================================================
# demo02.sh
# This shell script demonstrates the, hopefully, correct translation from shell
# to python for subset 1's "FOR" command
#
# Written by: Sameer Khan <sameer.khan7780@icloud.com>
# Date: 27-04-2026
# ==============================================================================

for i in 1 2 3
do
    echo $i
done

for word in this is a string
do
    echo $word
done

for file in *.c
do
    echo $file
done

for word in line
do
    keywords=word
    echo $word
done

for i in word
do
    echo hello world
    exit 1
done

echo "it's morbin time"
exit