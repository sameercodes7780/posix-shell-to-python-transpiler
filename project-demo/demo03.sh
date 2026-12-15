#!/bin/dash
# ==============================================================================
# demo03.sh
# This shell script demonstrates the, hopefully, correct translation from shell
# to python for subset 1's "CD", "READ" and "EXIT" commands
#
# Written by: Sameer Khan <sameer.khan7780@icloud.com>
# Date: 27-04-2026
# ==============================================================================

echo hello world
exit
echo this will not be printed
exit 0
echo this will double not be printed
exit 3
echo this will triple not be printed
exit 0

echo *
cd /tmp
echo *
cd ..
echo *
echo *
cd 2041/ass2

echo What is your name:
read name

echo What is your quest:
read quest

echo What is your favourite colour:
read colour

echo What is the airspeed velocity of an unladen swallow:
read velocity

echo Hello $name, my favourite colour is $colour too.